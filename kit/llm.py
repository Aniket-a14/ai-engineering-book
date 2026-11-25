"""llm.py: a small, provider-independent chat client.

Three implementations share one interface:

* OllamaLLM        talks to a local Ollama server (native /api/chat).
* OpenAICompatLLM  talks to any OpenAI-style /chat/completions endpoint
                   (OpenAI, Groq, OpenRouter, LM Studio, llama.cpp, vLLM, ...).
* MockLLM          scripted answers for tests; no network, no model.

Everything above this layer (prompts, validation, retrieval, agents) only
sees the `LLM` interface: chat(messages, **params) -> ChatResult.
"""
from __future__ import annotations

import json
import time
from dataclasses import dataclass, field
from typing import Any, Callable, Iterator, Protocol

import httpx

Message = dict[str, Any]  # {"role": "system"|"user"|"assistant"|"tool", "content": str, ...}


# --------------------------------------------------------------------------
# Result and error types
# --------------------------------------------------------------------------
@dataclass
class Usage:
    prompt_tokens: int = 0
    completion_tokens: int = 0

    @property
    def total_tokens(self) -> int:
        return self.prompt_tokens + self.completion_tokens


@dataclass
class ChatResult:
    text: str
    model: str
    usage: Usage = field(default_factory=Usage)
    latency_s: float = 0.0
    finish_reason: str | None = None
    tool_calls: list[dict[str, Any]] = field(default_factory=list)
    timings: dict[str, float] = field(default_factory=dict)  # provider extras, seconds


class LLMError(Exception):
    """Every provider failure is mapped to one of these kinds."""

    RETRYABLE = {"rate_limit", "timeout", "server", "connection"}

    def __init__(self, kind: str, message: str, status: int | None = None):
        super().__init__(f"[{kind}] {message}")
        self.kind = kind  # auth | bad_request | rate_limit | timeout | server | connection
        self.status = status

    @property
    def retryable(self) -> bool:
        return self.kind in self.RETRYABLE


class LLM(Protocol):
    name: str

    def chat(self, messages: list[Message], **params: Any) -> ChatResult: ...

    def stream(self, messages: list[Message], **params: Any) -> Iterator[str]: ...


def _kind_from_status(status: int) -> str:
    if status in (401, 403):
        return "auth"
    if status == 429:
        return "rate_limit"
    if status >= 500:
        return "server"
    return "bad_request"


def _request(client: httpx.Client, method: str, url: str, **kw: Any) -> httpx.Response:
    try:
        r = client.request(method, url, **kw)
    except httpx.TimeoutException as e:
        raise LLMError("timeout", str(e) or "request timed out") from e
    except httpx.TransportError as e:
        raise LLMError("connection", str(e) or "cannot connect") from e
    if r.status_code >= 400:
        raise LLMError(_kind_from_status(r.status_code), r.text[:300], r.status_code)
    return r


# --------------------------------------------------------------------------
# Ollama (native API)
# --------------------------------------------------------------------------
class OllamaLLM:
    """Local models through Ollama. Default URL: http://localhost:11434.

    Params understood by chat(): temperature, max_tokens, seed, stop,
    json_schema (dict) or json_mode (bool), tools (list), think (bool),
    timeout (seconds).
    """

    def __init__(self, model: str = "qwen3:1.7b", base_url: str = "http://localhost:11434",
                 keep_alive: str = "10m"):
        self.name = f"ollama:{model}"
        self.model = model
        self.base_url = base_url.rstrip("/")
        self.keep_alive = keep_alive

    def _payload(self, messages: list[Message], stream: bool, p: dict[str, Any]) -> dict[str, Any]:
        options: dict[str, Any] = {"temperature": p.get("temperature", 0.0)}
        if p.get("max_tokens") is not None:
            options["num_predict"] = p["max_tokens"]
        for key in ("seed", "stop", "num_ctx", "top_p", "top_k"):
            if key in p:
                options[key] = p[key]
        body: dict[str, Any] = {"model": self.model, "messages": messages, "stream": stream,
                                "options": options, "keep_alive": self.keep_alive}
        if p.get("json_schema") is not None:
            body["format"] = p["json_schema"]
        elif p.get("json_mode"):
            body["format"] = "json"
        if p.get("tools"):
            body["tools"] = p["tools"]
        body["think"] = bool(p.get("think", False))
        return body

    def chat(self, messages: list[Message], **params: Any) -> ChatResult:
        t0 = time.perf_counter()
        with httpx.Client(timeout=params.get("timeout", 120)) as c:
            r = _request(c, "POST", f"{self.base_url}/api/chat", json=self._payload(messages, False, params))
        data = r.json()
        msg = data.get("message", {})
        ns = 1e-9
        return ChatResult(
            text=msg.get("content", ""),
            model=data.get("model", self.model),
            usage=Usage(data.get("prompt_eval_count", 0), data.get("eval_count", 0)),
            latency_s=time.perf_counter() - t0,
            finish_reason=data.get("done_reason"),
            tool_calls=msg.get("tool_calls") or [],
            timings={
                "load_s": data.get("load_duration", 0) * ns,
                "prompt_eval_s": data.get("prompt_eval_duration", 0) * ns,
                "eval_s": data.get("eval_duration", 0) * ns,
                "total_s": data.get("total_duration", 0) * ns,
            },
        )

    def stream(self, messages: list[Message], **params: Any) -> Iterator[str]:
        try:
            with httpx.Client(timeout=params.get("timeout", 120)) as c:
                with c.stream("POST", f"{self.base_url}/api/chat",
                              json=self._payload(messages, True, params)) as r:
                    if r.status_code >= 400:
                        r.read()
                        raise LLMError(_kind_from_status(r.status_code), r.text[:300], r.status_code)
                    for line in r.iter_lines():
                        if not line:
                            continue
                        piece = json.loads(line).get("message", {}).get("content", "")
                        if piece:
                            yield piece
        except httpx.TimeoutException as e:
            raise LLMError("timeout", str(e) or "stream timed out") from e
        except httpx.TransportError as e:
            raise LLMError("connection", str(e) or "cannot connect") from e


# --------------------------------------------------------------------------
# OpenAI-compatible HTTP APIs
# --------------------------------------------------------------------------
class OpenAICompatLLM:
    """Any server that speaks POST {base_url}/chat/completions.

    Examples of base_url: https://api.openai.com/v1, http://localhost:11434/v1 (Ollama),
    http://localhost:1234/v1 (LM Studio), https://api.groq.com/openai/v1.
    """

    def __init__(self, model: str, base_url: str, api_key: str = "not-needed"):
        self.name = f"openai-compat:{model}"
        self.model = model
        self.base_url = base_url.rstrip("/")
        self.api_key = api_key

    def _headers(self) -> dict[str, str]:
        return {"Authorization": f"Bearer {self.api_key}", "Content-Type": "application/json"}

    def _payload(self, messages: list[Message], stream: bool, p: dict[str, Any]) -> dict[str, Any]:
        body: dict[str, Any] = {"model": self.model, "messages": messages, "stream": stream,
                                "temperature": p.get("temperature", 0.0)}
        if p.get("max_tokens") is not None:
            body["max_tokens"] = p["max_tokens"]
        for key in ("seed", "stop", "tools"):
            if p.get(key) is not None:
                body[key] = p[key]
        if p.get("json_mode"):
            body["response_format"] = {"type": "json_object"}
        if p.get("json_schema") is not None:
            body["response_format"] = {"type": "json_schema",
                                       "json_schema": {"name": "output", "schema": p["json_schema"], "strict": True}}
        return body

    def chat(self, messages: list[Message], **params: Any) -> ChatResult:
        t0 = time.perf_counter()
        with httpx.Client(timeout=params.get("timeout", 120)) as c:
            r = _request(c, "POST", f"{self.base_url}/chat/completions",
                         headers=self._headers(), json=self._payload(messages, False, params))
        data = r.json()
        choice = data["choices"][0]
        u = data.get("usage") or {}
        calls = []
        for tc in choice["message"].get("tool_calls") or []:
            fn = tc.get("function", {})
            args = fn.get("arguments", {})
            calls.append({"function": {"name": fn.get("name"),
                                       "arguments": json.loads(args) if isinstance(args, str) else args}})
        return ChatResult(
            text=choice["message"].get("content") or "",
            model=data.get("model", self.model),
            usage=Usage(u.get("prompt_tokens", 0), u.get("completion_tokens", 0)),
            latency_s=time.perf_counter() - t0,
            finish_reason=choice.get("finish_reason"),
            tool_calls=calls,
        )

    def stream(self, messages: list[Message], **params: Any) -> Iterator[str]:
        try:
            with httpx.Client(timeout=params.get("timeout", 120)) as c:
                with c.stream("POST", f"{self.base_url}/chat/completions", headers=self._headers(),
                              json=self._payload(messages, True, params)) as r:
                    if r.status_code >= 400:
                        r.read()
                        raise LLMError(_kind_from_status(r.status_code), r.text[:300], r.status_code)
                    for line in r.iter_lines():
                        if not line.startswith("data:"):
                            continue
                        chunk = line[5:].strip()
                        if chunk == "[DONE]":
                            break
                        delta = json.loads(chunk)["choices"][0]["delta"].get("content")
                        if delta:
                            yield delta
        except httpx.TimeoutException as e:
            raise LLMError("timeout", str(e) or "stream timed out") from e
        except httpx.TransportError as e:
            raise LLMError("connection", str(e) or "cannot connect") from e


# --------------------------------------------------------------------------
# Mock model for tests
# --------------------------------------------------------------------------
Script = list[Any] | Callable[[list[Message]], Any]


class MockLLM:
    """Deterministic stand-in for a model.

    `script` is either a list consumed in order, or a function(messages) -> item.
    An item is a string (the reply), a ChatResult, or an Exception (raised).
    Every call is recorded in `.calls`, so tests can assert on the exact prompt.
    """

    def __init__(self, script: Script, name: str = "mock", latency_s: float = 0.0):
        self.name = name
        self.script = script
        self.latency_s = latency_s
        self.calls: list[dict[str, Any]] = []
        self._i = 0

    def _next(self, messages: list[Message]) -> Any:
        if callable(self.script):
            return self.script(messages)
        if self._i >= len(self.script):
            raise AssertionError(f"MockLLM script exhausted after {self._i} calls")
        item = self.script[self._i]
        self._i += 1
        return item

    def chat(self, messages: list[Message], **params: Any) -> ChatResult:
        self.calls.append({"messages": messages, "params": params})
        if self.latency_s:
            time.sleep(self.latency_s)
        item = self._next(messages)
        if isinstance(item, Exception):
            raise item
        if isinstance(item, ChatResult):
            return item
        words = len(str(item).split())
        prompt_words = sum(len(str(m.get("content", "")).split()) for m in messages)
        return ChatResult(text=str(item), model=self.name, usage=Usage(prompt_words, words),
                          latency_s=self.latency_s, finish_reason="stop")

    def stream(self, messages: list[Message], **params: Any) -> Iterator[str]:
        text = self.chat(messages, **params).text
        for word in text.split(" "):
            yield word + " "


# --------------------------------------------------------------------------
# Retries
# --------------------------------------------------------------------------
class RetryingLLM:
    """Wrap any LLM; retry only errors that are worth retrying (429, 5xx, timeouts)."""

    def __init__(self, inner: LLM, max_attempts: int = 3, base_delay_s: float = 0.5,
                 sleep: Callable[[float], None] = time.sleep):
        self.inner = inner
        self.name = inner.name
        self.max_attempts = max_attempts
        self.base_delay_s = base_delay_s
        self.sleep = sleep
        self.attempts_used = 0

    def chat(self, messages: list[Message], **params: Any) -> ChatResult:
        for attempt in range(1, self.max_attempts + 1):
            self.attempts_used = attempt
            try:
                return self.inner.chat(messages, **params)
            except LLMError as e:
                if not e.retryable or attempt == self.max_attempts:
                    raise
                self.sleep(self.base_delay_s * 2 ** (attempt - 1))
        raise AssertionError("unreachable")

    def stream(self, messages: list[Message], **params: Any) -> Iterator[str]:
        return self.inner.stream(messages, **params)
