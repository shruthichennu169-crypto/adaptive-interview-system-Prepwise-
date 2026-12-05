import json
from collections import Counter

path = "evaluation/stage4_error_analysis/error_analysis_report.json"

with open(path, encoding="utf-8") as f:
    data = json.load(f)

errors = data["analysis"]["false_predictions"]

symbols = Counter(
    item["predicted_skill"].strip()
    for item in errors
    if item["predicted_skill"].strip()
    and not any(ch.isalnum() for ch in item["predicted_skill"])
)

print("PUNCTUATION / SYMBOL FALSE PREDICTIONS")
for symbol, count in symbols.most_common(30):
    print(repr(symbol), ":", count)
