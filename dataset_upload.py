import os
from dotenv import load_dotenv
from langsmith import Client
import json

load_dotenv()

client = Client()

# Create dataset
dataset = client.create_dataset(
    dataset_name="tool-routing-eval-v1"
)

# Load local json
with open("dataset.json", "r") as f:
    data = json.load(f)

# Add examples
for row in data:

    client.create_example(
        dataset_id=dataset.id,

        inputs={
            "question": row["question"]
        },

        outputs={
            "expected_tool": row["expected_tool"]
        }
    )

print("Dataset uploaded")