from langsmith import evaluate
from dotenv import load_dotenv
from main import ask_agent
from evaluator import tool_selection_evaluator

load_dotenv()

results = evaluate(

    ask_agent,

    data="dataset_ev",

    evaluators=[
        tool_selection_evaluator
    ],

    experiment_prefix=
        "tool-routing-test"
)

print(results)