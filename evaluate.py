import json
import os

score = 85

report = {
    "score": score
}

with open("evaluation_report.json", "w") as f:
    json.dump(report, f)

print(f"Score = {score}")