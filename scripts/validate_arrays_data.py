
import json
from pathlib import Path
from collections import Counter

ROOT = Path(__file__).resolve().parent.parent
BASE = ROOT / "resources/dsa"

def load_json(path):
    with open(path, encoding="utf-8") as f:
        return json.load(f)

errors = []
checks = []

def check(condition, success, failure):
    if condition:
        checks.append(success)
    else:
        errors.append(failure)

# Load question bank
question_data = load_json(BASE / "questions/arrays.json")
questions = question_data["questions"]

question_ids = [q["questionId"] for q in questions]
question_map = {q["questionId"]: q for q in questions}

# Check question bank
check(
    len(question_ids) == len(set(question_ids)),
    "Question IDs are unique",
    "Duplicate question IDs found"
)

check(
    question_data["totalQuestions"] == len(questions),
    "Question count matches metadata",
    "Question count does not match metadata"
)

distribution = Counter(q["questionType"] for q in questions)

expected_distribution = {
    "Coding": 5,
    "MCQ": 2,
    "Theory": 2,
    "Output Based": 1
}

check(
    dict(distribution) == expected_distribution,
    "Question type distribution is correct",
    f"Incorrect question distribution: {dict(distribution)}"
)

# Check individual questions
for q in questions:
    qid = q["questionId"]
    qtype = q["questionType"]

    check(
        bool(q.get("title")) and bool(q.get("description")),
        f"{qid}: title and description exist",
        f"{qid}: missing title or description"
    )

    check(
        q.get("difficulty") in ["Easy", "Medium", "Hard"],
        f"{qid}: valid difficulty",
        f"{qid}: invalid difficulty"
    )

    if qtype == "Coding":
        check(
            bool(q.get("sampleTestCases")) and bool(q.get("hiddenTestCases")),
            f"{qid}: sample and hidden tests exist",
            f"{qid}: missing sample or hidden tests"
        )

    elif qtype == "MCQ" or qtype == "Output Based":
        option_ids = [o["optionId"] for o in q.get("options", [])]
        check(
            q.get("correctAnswer") in option_ids,
            f"{qid}: correct answer matches an option",
            f"{qid}: invalid correct answer"
        )

    elif qtype == "Theory":
        check(
            bool(q.get("expectedAnswerPoints")),
            f"{qid}: expected answer points exist",
            f"{qid}: missing expected answer points"
        )

# Check reference solutions
coding_ids = {
    q["questionId"]
    for q in questions
    if q["questionType"] == "Coding"
}

for language in ["java", "python", "c"]:
    solution_data = load_json(
        BASE / f"solutions/arrays/{language}.json"
    )

    solutions = solution_data["solutions"]
    solution_ids = [s["questionId"] for s in solutions]

    check(
        len(solution_ids) == len(set(solution_ids)),
        f"{language.upper()}: solution IDs are unique",
        f"{language.upper()}: duplicate solution IDs"
    )

    check(
        set(solution_ids) == coding_ids,
        f"{language.upper()}: every coding question has a solution",
        f"{language.upper()}: missing or extra solution IDs"
    )

    check(
        bool(solution_data.get("language")) and bool(solution_data.get("topic")),
        f"{language.upper()}: language and topic metadata exist",
        f"{language.upper()}: missing language or topic metadata"
    )

    for solution in solutions:
        check(
            bool(solution.get("sourceCode")),
            f"{language.upper()} {solution['questionId']}: source code exists",
            f"{language.upper()} {solution['questionId']}: source code is empty"
        )

# Check question-to-subtopic references
topic_data = load_json(BASE / "topics/arrays.json")
subtopics = topic_data.get("subtopics", [])
subtopic_ids = {s["subtopicId"] for s in subtopics}

if subtopic_ids:
    for q in questions:
        check(
            q.get("subtopicId") in subtopic_ids,
            f"{q['questionId']}: subtopic reference exists",
            f"{q['questionId']}: unknown subtopic {q.get('subtopicId')}"
        )
else:
    checks.append("Subtopic reference check skipped: inspect topic JSON structure")

# Final report
print("\n========== ARRAYS DATA VALIDATION ==========\n")

for item in checks:
    print("PASS:", item)

for item in errors:
    print("FAIL:", item)

print("\nChecks passed:", len(checks))
print("Errors:", len(errors))

if errors:
    print("\nVALIDATION FAILED")
    raise SystemExit(1)
else:
    print("\nALL DATA CHECKS PASSED!")
