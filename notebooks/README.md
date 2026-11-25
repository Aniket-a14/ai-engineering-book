# Read the notebook labs

Read the [book PDF](https://github.com/Aniket-a14/ai-engineering-book/blob/main/book/AI-Engineering-From-Understanding-to-Building.pdf) alongside these labs. Each notebook includes chapter links back to the PDF.

Open [Google Colab](https://colab.research.google.com), choose **File > Upload notebook**, and select one of the notebooks below. Colab runs in Google's cloud, so its setup does not install software on your computer. Read the saved outputs first, then run the cells when you are ready.

The setup cell installs packages and starts Ollama in the Colab runtime. It does not install anything on your computer. It pulls the small local models used by that part. The examples call Ollama in Parts 1, 2, 3, 4, 5, 7 and 10; Parts 6, 8 and 9 do not call an Ollama model. The setup cell was not run on Colab; its install command was checked against [Ollama's official install documentation](https://ollama.com/download/linux).

| Part | Chapters | Notebook |
| --- | --- | --- |
| 1 | 1–4 | [Open in Colab](https://colab.research.google.com/github/Aniket-a14/ai-engineering-book/blob/main/notebooks/Part-01-Thinking-and-working-like-an-AI-engineer.ipynb) · [Thinking and working like an AI engineer](Part-01-Thinking-and-working-like-an-AI-engineer.ipynb) |
| 2 | 5–10 | [Open in Colab](https://colab.research.google.com/github/Aniket-a14/ai-engineering-book/blob/main/notebooks/Part-02-Working-with-AI-as-an-engineering-partner.ipynb) · [Working with AI as an engineering partner](Part-02-Working-with-AI-as-an-engineering-partner.ipynb) |
| 3 | 11–16 | [Open in Colab](https://colab.research.google.com/github/Aniket-a14/ai-engineering-book/blob/main/notebooks/Part-03-Understanding-AI-models-practically.ipynb) · [Understanding AI models practically](Part-03-Understanding-AI-models-practically.ipynb) |
| 4 | 17–22 | [Open in Colab](https://colab.research.google.com/github/Aniket-a14/ai-engineering-book/blob/main/notebooks/Part-04-Building-reliable-LLM-applications.ipynb) · [Building reliable LLM applications](Part-04-Building-reliable-LLM-applications.ipynb) |
| 5 | 23–29 | [Open in Colab](https://colab.research.google.com/github/Aniket-a14/ai-engineering-book/blob/main/notebooks/Part-05-Retrieval-augmented-generation-and-AI-memory.ipynb) · [Retrieval-augmented generation and AI memory](Part-05-Retrieval-augmented-generation-and-AI-memory.ipynb) |
| 6 | 30–34 | [Open in Colab](https://colab.research.google.com/github/Aniket-a14/ai-engineering-book/blob/main/notebooks/Part-06-AI-agents-and-intelligent-systems.ipynb) · [AI agents and intelligent systems](Part-06-AI-agents-and-intelligent-systems.ipynb) |
| 7 | 35–38 | [Open in Colab](https://colab.research.google.com/github/Aniket-a14/ai-engineering-book/blob/main/notebooks/Part-07-Practical-machine-learning-and-model-adaptation.ipynb) · [Practical machine learning and model adaptation](Part-07-Practical-machine-learning-and-model-adaptation.ipynb) |
| 8 | 39–42 | [Open in Colab](https://colab.research.google.com/github/Aniket-a14/ai-engineering-book/blob/main/notebooks/Part-08-Multimodal-and-real-time-AI.ipynb) · [Multimodal and real-time AI](Part-08-Multimodal-and-real-time-AI.ipynb) |
| 9 | 43–51 | [Open in Colab](https://colab.research.google.com/github/Aniket-a14/ai-engineering-book/blob/main/notebooks/Part-09-Building-production-ready-AI-systems.ipynb) · [Building production-ready AI systems](Part-09-Building-production-ready-AI-systems.ipynb) |
| 10 | 52–58 | [Open in Colab](https://colab.research.google.com/github/Aniket-a14/ai-engineering-book/blob/main/notebooks/Part-10-Complete-engineering-projects.ipynb) · [Complete engineering projects](Part-10-Complete-engineering-projects.ipynb) |

On the free Colab CPU runtime, the first model pull can take a few minutes and generation is slower. Choose **Runtime > Change runtime type** to use a GPU runtime when available.

## Troubleshooting

- If a package import fails, run the setup cell again and wait for it to finish.
- If Ollama is unreachable, rerun setup and check that the model server started.
- If a model is missing, rerun setup so its `ollama pull` command can finish.
- If generation is slow, use a GPU runtime or try the mock examples first.
- If a project file is missing, run the notebook cells from top to bottom.
