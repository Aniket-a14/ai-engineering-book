def calculate(expression):
    allowed = {"2+2": 4, "10-3": 7}
    if expression not in allowed:
        raise ValueError("expression not allowed")
    return allowed[expression]

request = {"tool": "calculate", "arguments": {"expression": "2+2"}}
if request["tool"] != "calculate" or set(request["arguments"]) != {"expression"}:
    raise ValueError("invalid tool request")
print(f"validated tool result={calculate(request['arguments']['expression'])}")
print("tool=calculate; validated=true")
print(f"request={request}")
