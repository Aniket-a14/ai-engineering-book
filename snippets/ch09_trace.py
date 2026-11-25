files = {
    "main.py": "from service import answer\n",
    "service.py": "from model import complete\ndef answer(text): return complete(text)\n",
    "model.py": "def complete(text): return text\n",
}
for name, text in files.items():
    print(f"{name}: {'answer' if 'answer' in text else 'complete'}")
print("path: handle -> answer -> complete")
