from upsonic import Agent, Task
from models.eval_models import TestInstance, ModelEvaluation

class EvaluatorAgent:
    def __init__(self):
        self.agent = Agent(
            name="Evaluator",
            role="Strict Grading Engine",
            model="openai/gpt-4o",
            goal="Grade LLM responses against exact expected outcomes."
        )

    def grade(self, test: TestInstance, actual_response: str) -> ModelEvaluation:
        prompt = (
            f"Evaluate the following AI response against the strictly expected outcome.\n\n"
            f"Problem Statement: {test.problem_statement}\n"
            f"Expected Outcome: {test.expected_outcome}\n\n"
            f"Actual Response: {actual_response}\n\n"
            "Grade the accuracy strictly from 0.0 to 100.0, identifying missing constraints or logical errors. "
            "Provide a one-sentence rationale feedback."
        )
        task = Task(prompt, response_format=ModelEvaluation)
        self.agent.do(task)
        return task.response
