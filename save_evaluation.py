
import os
import json
from dotenv import load_dotenv
from adaption import Adaption

load_dotenv()

client = Adaption(api_key=os.getenv("ADAPTION_API_KEY"))

dataset_id = "b00442bc-f4b3-48b8-a825-69c2abe180ed"

dataset = client.datasets.get(dataset_id)
evaluation = client.datasets.get_evaluation(dataset_id)

report = {
    "project": "ResumeIQ",
    "dataset_name": dataset.name,
    "dataset_id": dataset.dataset_id,
    "status": dataset.status,
    "row_count": dataset.row_count,
    "evaluation": evaluation.model_dump(mode="json")
}

with open("evaluation_report.json", "w", encoding="utf-8") as file:
    json.dump(report, file, indent=4, ensure_ascii=False)

print("Evaluation report saved successfully.")
print("File: evaluation_report.json")
