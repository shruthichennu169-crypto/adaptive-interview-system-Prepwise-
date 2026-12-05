
import json
from pathlib import Path
from collections import Counter

question_dir = Path("resources/dsa/questions")
files = sorted(question_dir.glob("*.json"))

expected_topics = {
    "arrays", "strings", "searching", "sorting",
    "linked-lists", "stacks", "queues", "recursion",
    "hashing", "trees", "bst", "heaps", "graphs",
    "greedy", "dynamic-programming"
}

valid_types = {
    "Coding", "MCQ", "Theory", "Theory and Interview", "Output Based"
}
valid_difficulties = {"Easy", "Medium", "Hard"}

errors = []
all_ids = set()
total_questions = 0

if len(files) != 15:
    errors.append(f"Expected 15 question files, found {len(files)}")

found_topics = {file.stem for file in files}

if found_topics != expected_topics:
    errors.append(
        f"Topic mismatch. Missing: {expected_topics - found_topics}"
    )

for path in files:
    try:
        data = json.loads(path.read_text(encoding="utf-8"))
    except Exception as exc:
        errors.append(f"{path}: Invalid JSON: {exc}")
        continue

    questions = data.get("questions", [])

    if len(questions) != 10:
        errors.append(
            f"{path}: Expected 10 questions, found {len(questions)}"
        )

    type_counts = Counter()
    difficulty_counts = Counter()

    for q in questions:
        qid = q.get("questionId")

        if not qid:
            errors.append(f"{path}: Question missing questionId")
        elif qid in all_ids:
            errors.append(f"Duplicate question ID: {qid}")
        else:
            all_ids.add(qid)

        for field in ("title", "description", "difficulty"):
            if not q.get(field):
                errors.append(f"{path}: {qid} missing {field}")

        # Support both old and new question formats.
        question_type = q.get("type") or q.get("questionType")

        if not question_type:
            errors.append(f"{path}: {qid} missing question type")
        elif question_type not in valid_types:
            errors.append(
                f"{path}: {qid} has invalid type: {question_type}"
            )

        if q.get("difficulty") not in valid_difficulties:
            errors.append(f"{path}: {qid} has invalid difficulty")

        if question_type == "Coding":
            for field in ("inputFormat", "constraints"):
                if not q.get(field):
                    errors.append(
                        f"{path}: Coding question {qid} missing {field}"
                    )

            # Older format: sampleTestCases
            old_samples = q.get("sampleTestCases")

            # Newer format: sampleInput, sampleOutput, testCases
            new_samples = (
                q.get("sampleInput")
                and q.get("sampleOutput")
                and q.get("testCases")
            )

            if not old_samples and not new_samples:
                errors.append(
                    f"{path}: Coding question {qid} missing sample cases"
                )

        # Check this field only when the newer format provides it.
        if (
            "solutionRequired" in q
            and question_type != "Coding"
            and q["solutionRequired"] is not False
        ):
            errors.append(
                f"{path}: Non-coding question {qid} "
                "should not require a coding solution"
            )

        type_counts[question_type] += 1
        difficulty_counts[q.get("difficulty")] += 1

    total_questions += len(questions)

    print(f"\n{path.stem}: {len(questions)} questions")
    print("  Types:", dict(type_counts))
    print("  Difficulties:", dict(difficulty_counts))

print("\nTOTAL TOPIC FILES:", len(files))
print("TOTAL QUESTIONS:", total_questions)
print("UNIQUE QUESTION IDS:", len(all_ids))

if errors:
    print("\nVALIDATION ERRORS:")
    for error in errors:
        print("-", error)

    raise SystemExit("QUESTION BANK VALIDATION FAILED")

print("\nALL QUESTION BANK STRUCTURE CHECKS PASSED")
