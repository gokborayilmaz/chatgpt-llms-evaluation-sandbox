import os
import sys
import time
from dotenv import load_dotenv

from agents.dataset_agent import DatasetAgent
from agents.worker_agent import WorkerAgent
from agents.evaluator_agent import EvaluatorAgent
from config.constants import MODELS_TO_TEST
from models.eval_models import EvaluationResult

def main():
    load_dotenv()
    if not os.getenv("OPENAI_API_KEY"):
        print("❌ Error: OPENAI_API_KEY not found.")
        print("   Copy .env.example to .env and add your key.")
        sys.exit(1)

    print("🚀 Starting ChatGPT LLMs Evaluation Sandbox...\n")
    
    topic = input("Enter a context or topic for the tests (default: 'Python Code Optimization constraints'): ").strip()
    if not topic:
        topic = "Python Code Optimization constraints"

    print(f"\n🧠 Generating 20 tricky test instances for topic: '{topic}'...")
    try:
        dataset_agent = DatasetAgent()
        dataset = dataset_agent.generate_dataset(topic)
        print(f"✅ Generated {len(dataset.tests)} tests successfully.\n")
    except Exception as e:
        print(f"❌ Failed to generate dataset: {e}")
        sys.exit(1)

    evaluator_agent = EvaluatorAgent()
    results = []

    for model_name in MODELS_TO_TEST:
        print(f"=====================================")
        print(f"🤖 Benchmarking Model: {model_name}")
        print(f"=====================================")
        
        worker = WorkerAgent(model_name)
        
        total_score = 0.0
        start_time = time.time()
        
        for i, test in enumerate(dataset.tests, 1):
            actual_response = worker.solve(test)
            evaluation = evaluator_agent.grade(test, actual_response)
            total_score += evaluation.accuracy_score
            
        elapsed_time = time.time() - start_time
        avg_score = total_score / len(dataset.tests)
        
        print(f"⏱️ Time Taken: {elapsed_time:.2f} seconds")
        print(f"🎯 Avg Accuracy: {avg_score:.2f}/100.00\n")
        
        results.append(EvaluationResult(
            model_name=model_name,
            performance_time_seconds=elapsed_time,
            accuracy_score=avg_score,
            feedback=f"Completed {len(dataset.tests)} tasks with avg score {avg_score:.2f} in {elapsed_time:.2f}s"
        ))

    print("\n🏆 FINAL LEADERBOARD")
    print("-" * 65)
    sorted_results = sorted(results, key=lambda x: (-x.accuracy_score, x.performance_time_seconds))
    
    for rank, res in enumerate(sorted_results, 1):
        print(f" #{rank} | 🤖 {res.model_name:<20} | 🎯 {res.accuracy_score:>6.2f} | ⏱️ {res.performance_time_seconds:>6.2f}s")
    print("-" * 65)

if __name__ == "__main__":
    main()
