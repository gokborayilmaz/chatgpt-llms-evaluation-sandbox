import os
import time
import streamlit as st
import pandas as pd
from dotenv import load_dotenv

from agents.dataset_agent import DatasetAgent
from agents.worker_agent import WorkerAgent
from agents.evaluator_agent import EvaluatorAgent
from config.constants import MODELS_TO_TEST
from models.eval_models import EvaluationResult

load_dotenv()

st.set_page_config(page_title="LLM Eval Sandbox", page_icon="🏆", layout="centered")

st.title("🏆 ChatGPT LLMs Evaluation Sandbox")
st.markdown("Automated benchmark suite orchestrating LLM evaluation dynamically across tricky test sets.")

topic = st.text_input("Enter Topic/Context for Tests:", "Python Code Optimization")

if st.button("Run Evaluation Benchmark"):
    if not os.getenv("OPENAI_API_KEY"):
        st.error("❌ OPENAI_API_KEY is not set.")
    else:
        st.divider()
        st.subheader(f"🧠 Generating Test Dataset")
        
        with st.spinner(f"Agent 1 (Dataset Creator) is dynamically writing 20 edge-case test queries for: '{topic}'..."):
            dataset_agent = DatasetAgent()
            try:
                dataset = dataset_agent.generate_dataset(topic)
                st.success(f"✅ Generated {len(dataset.tests)} tests successfully!")
            except Exception as e:
                st.error(f"Failed to generate dataset: {e}")
                st.stop()
        
        evaluator_agent = EvaluatorAgent()
        results = []
        
        st.divider()
        st.subheader("🤖 LLM Benchmarking Pipeline")
        
        progress_bar = st.progress(0)
        status_text = st.empty()
        
        total_steps = len(MODELS_TO_TEST) * len(dataset.tests)
        
        for idx, model_name in enumerate(MODELS_TO_TEST):
            with st.expander(f"Benchmarking Model: {model_name}", expanded=True):
                worker = WorkerAgent(model_name)
                
                total_score = 0.0
                start_time = time.time()
                
                for i, test in enumerate(dataset.tests, 1):
                    status_text.text(f"Evaluating {model_name} | Query {i}/{len(dataset.tests)}...")
                    
                    actual_response = worker.solve(test)
                    evaluation = evaluator_agent.grade(test, actual_response)
                    total_score += evaluation.accuracy_score
                    
                    overall_progress = (idx * len(dataset.tests) + i) / total_steps
                    progress_bar.progress(overall_progress)
                
                elapsed_time = time.time() - start_time
                avg_score = total_score / len(dataset.tests)
                
                st.write(f"⏱️ **Time Taken:** {elapsed_time:.2f} seconds")
                st.write(f"🎯 **Avg Accuracy:** {avg_score:.2f} / 100")
                
                results.append(EvaluationResult(
                    model_name=model_name,
                    performance_time_seconds=elapsed_time,
                    accuracy_score=avg_score,
                    feedback=f"Completed {len(dataset.tests)} tasks with avg score {avg_score:.2f} in {elapsed_time:.2f}s"
                ))

        status_text.text("Benchmarking Complete!")
        
        st.divider()
        st.subheader("🏆 FINAL LEADERBOARD")
        
        sorted_results = sorted(results, key=lambda x: (-x.accuracy_score, x.performance_time_seconds))
        
        df_results = []
        for rank, res in enumerate(sorted_results, 1):
            df_results.append({
                "Rank": rank,
                "Model": res.model_name,
                "Accuracy Score": round(res.accuracy_score, 2),
                "Time Taken (s)": round(res.performance_time_seconds, 2)
            })
            
        st.dataframe(pd.DataFrame(df_results), use_container_width=True)
        st.balloons()
