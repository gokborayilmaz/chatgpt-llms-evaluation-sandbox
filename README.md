# 🏆 ChatGPT LLMs Evaluation Sandbox Agent Team

## Every day New AI Agent Twitter Series Day -4- Agent 

An AI-powered automated benchmark team designed to dynamically generate accurate dataset test-suites and automatically evaluate multiple LLM models (GPT-4.1, GPT-4o, GPT-4o-mini) simultaneously.

## Architecture

This sandbox uses:
- **3 Specialized Agents** — Dataset Creator, Worker LLM, Evaluator
- **Dynamic Orchestration** — Instantiates workers seamlessly using varying string aliases
- **Testing Logic** — Grades output speed (Performance) natively while grading responses (Accuracy) using a Strict LLM judge
- **Structured Output** — Pydantic `Dataset` and `EvaluationResult` models
- **Clean Aggregation** — Auto-renders a sorted Leaderboard on standard-out

### Agent Details

| Property | Value |
|---|---|
| **Name** | Evaluation Sandbox Team |
| **Role** | Strict Assessment Framework |
| **Default Evaluator** | `openai/gpt-4o` |
| **Memory** | None (Direct Execution) |
| **Iterative Execution** | Pipeline iteration per model string |
| **Safety** | Pure function evaluations targeting generated output |

## Installation

### Clone Repository
```bash
git clone https://github.com/your-username/chatgpt-llms-evaluation-sandbox.git
cd chatgpt-llms-evaluation-sandbox
```
### Create Virtual Environment
```bash
uv venv
.venv\Scripts\activate        # Windows
source .venv/bin/activate     # macOS/Linux
```
### Install Dependencies
```bash
uv pip install -r requirements.txt
```
### Configure Environment
```bash
cp .env.example .env
# Edit .env and add your OPENAI_API_KEY
```

## Usage 

You can run this orchestration directly from your CLI or launch the dynamic Streamlit UI.

### CLI Mode

```bash
python main.py
```

Prompts you for a test topic (defaults to 'Python Code Optimization constraints'), rapidly generates a test bank of 20 distinct scenarios, benches models across them, and renders the result as a text-based Leaderboard.

### Streamlit UI Mode

```bash
streamlit run streamlit_app.py
```

Opens a simple web layout so you can enter your test topic and watch the benchmark process generate outputs and render the final table live using progress bars.

## File Structure

```text
chatgpt-llms-evaluation-sandbox/
├── README.md               # This file
├── main.py                 # Core orchestration pipeline
├── requirements.txt        # Python dependencies
├── .env.example            # Environment variable template
├── agents/
│   ├── __init__.py
│   ├── dataset_agent.py    # Generates 20 target criteria tests 
│   ├── worker_agent.py     # Wraps the dynamic LLM subject 
│   └── evaluator_agent.py  # Grades outcomes vs instructions strictly
├── models/
│   ├── __init__.py
│   └── eval_models.py      # Pydantic models (TestInstance, Dataset, etc.)
└── config/
    └── constants.py        # Model names mapped into tests
```

## Configuration

Edit `config/constants.py` to customize the tested models:

| Constant | Default | Description |
|---|---|---|
| `MODELS_TO_TEST` | `['openai/gpt-4o', 'openai/gpt-4o-mini', 'openai/gpt-4-turbo']` | List of target LLM arrays to dynamically wrap via `WorkerAgent` |

## Powered By

- **Upsonic** v0.73.2 — Agent framework
