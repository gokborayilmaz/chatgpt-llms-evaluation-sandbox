from upsonic import Agent, Task
from models.eval_models import Dataset

class DatasetAgent:
    def __init__(self):
        self.agent = Agent(
            name="Dataset Creator",
            role="AI Benchmarking Expert",
            model="openai/gpt-4o",
            goal="Generate a dataset of tricky, diverse prompts to accurately stress-test AI models."
        )

    def generate_dataset(self, test_topic: str) -> Dataset:
        prompt = (
            f"Generate exactly 20 tricky test instructions based on the topic: '{test_topic}'.\n\n"
            "Each instruction should be challenging, edge-cased, or contain specific constraints that a standard LLM might fail. "
            "Also define exactly what the correct outcome must contain."
        )
        task = Task(prompt, response_format=Dataset)
        self.agent.do(task)
        return task.response
