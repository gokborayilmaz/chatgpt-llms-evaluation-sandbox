from upsonic import Agent, Task
from models.eval_models import TestInstance

class WorkerAgent:
    def __init__(self, model_name: str):
        self.agent = Agent(
            name=f"Worker LLM",
            role="Task Execution Engine",
            model=model_name,
            goal="Answer the given prompt as accurately as possible."
        )

    def solve(self, test: TestInstance) -> str:
        task = Task(test.problem_statement)
        self.agent.do(task)
        return str(task.response)
