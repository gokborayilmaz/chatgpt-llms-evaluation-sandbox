from typing import List
from pydantic import BaseModel, Field

class TestInstance(BaseModel):
    problem_statement: str = Field(description="A distinct, tricky test prompt or problem to solve")
    expected_outcome: str = Field(description="What a correct output must functionally contain or sound like to be marked accurate")

class Dataset(BaseModel):
    tests: List[TestInstance] = Field(description="List of exactly 20 tricky test instances")

class ModelEvaluation(BaseModel):
    accuracy_score: float = Field(description="Score from 0.0 to 100.0 based on how well it followed the expected outcome")
    feedback: str = Field(description="Brief reason for the score")

class FinalLeaderboard(BaseModel):
    summary: str = Field(description="A brief summary analysis of the evaluation run")

class EvaluationResult(BaseModel):
    model_name: str
    performance_time_seconds: float
    accuracy_score: float
    feedback: str
