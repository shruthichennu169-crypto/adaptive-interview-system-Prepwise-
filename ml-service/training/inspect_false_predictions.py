import json

path = "evaluation/stage4_error_analysis/error_analysis_report.json"

with open(path, encoding="utf-8") as f:
    data = json.load(f)

errors = data["analysis"]["false_predictions"]

words = ["engineering", "•", "design", "production", "management"]

print("FALSE PREDICTION EXAMPLES")

for word in words:
    print("\n###", repr(word))
    count = 0

    for item in errors:
        if item["predicted_skill"].strip().casefold() == word:
            print("Resume:", item["resume_index"])
            print("Prediction:", repr(item["predicted_skill"]))
            print("Context:", item["context"])
            print("-" * 60)

            count += 1
            if count == 3:
                break

    if count == 0:
        print("No examples found.")
