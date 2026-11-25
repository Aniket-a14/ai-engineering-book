class Model:
    def __init__(self, name, fails=False):
        self.name, self.fails = name, fails
    def chat(self, prompt):
        if self.fails:
            raise TimeoutError("temporary timeout")
        return f"{self.name}: {prompt.upper()}"
routes = {"classify": [Model("primary", True), Model("backup")]}
def run(task, prompt):
    if task not in routes:
        raise KeyError(task)
    for model in routes[task]:
        try:
            return model.chat(prompt)
        except TimeoutError:
            print(f"retryable failure: {model.name}")
print(run("classify", "billing"))
