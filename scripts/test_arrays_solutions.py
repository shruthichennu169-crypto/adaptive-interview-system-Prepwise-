
import json
import subprocess
import tempfile
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent

QUESTION_FILE = ROOT / "resources/dsa/questions/arrays.json"
SOLUTION_DIR = ROOT / "resources/dsa/solutions/arrays"

LANGUAGES = ["java", "python", "c"]


def load_json(path):
    with open(path, "r", encoding="utf-8") as file:
        return json.load(file)


def normalize(text):
    return " ".join(text.split())


def run_command(command, input_data="", timeout=5):
    return subprocess.run(
        command,
        input=input_data,
        text=True,
        capture_output=True,
        timeout=timeout
    )


def test_solution(language, source_code, test_cases):
    results = []

    with tempfile.TemporaryDirectory() as temp:
        folder = Path(temp)

        if language == "java":
            source = folder / "Main.java"
            source.write_text(source_code, encoding="utf-8")

            compile_result = run_command(
                ["javac", str(source)],
                timeout=30
            )

            if compile_result.returncode != 0:
                return [("COMPILE FAIL", compile_result.stderr)]

            command = ["java", "-cp", str(folder), "Main"]

        elif language == "python":
            source = folder / "solution.py"
            source.write_text(source_code, encoding="utf-8")
            command = [sys.executable, str(source)]

        else:
            source = folder / "solution.c"
            executable = folder / "solution.exe"
            source.write_text(source_code, encoding="utf-8")

            compile_result = run_command(
                [
                    "gcc",
                    "-std=c11",
                    "-O2",
                    str(source),
                    "-o",
                    str(executable)
                ],
                timeout=30
            )

            if compile_result.returncode != 0:
                return [("COMPILE FAIL", compile_result.stderr)]

            command = [str(executable)]

        for index, test in enumerate(test_cases, start=1):
            try:
                result = run_command(command, test["input"])

                if result.returncode != 0:
                    results.append(
                        (f"TEST {index} FAIL", result.stderr)
                    )
                    continue

                actual = normalize(result.stdout)
                expected = normalize(test["output"])

                if actual == expected:
                    results.append((f"TEST {index} PASS", ""))
                else:
                    results.append((
                        f"TEST {index} FAIL",
                        f"Expected: {expected}\nActual: {actual}"
                    ))

            except subprocess.TimeoutExpired:
                results.append((f"TEST {index} TIMEOUT", ""))

    return results


def main():
    questions_data = load_json(QUESTION_FILE)
    questions = {
        q["questionId"]: q
        for q in questions_data["questions"]
    }

    total_pass = 0
    total_fail = 0
    total_tests = 0

    print("\n========== PREPWISE ARRAYS TEST REPORT ==========\n")

    for language in LANGUAGES:
        solution_file = SOLUTION_DIR / f"{language}.json"
        solution_data = load_json(solution_file)

        print(f"\n========== {language.upper()} ==========\n")

        for solution in solution_data["solutions"]:
            question_id = solution["questionId"]
            question = questions.get(question_id)

            if question is None:
                print(f"{question_id}: QUESTION NOT FOUND")
                total_fail += 1
                continue

            test_cases = (
                question.get("sampleTestCases", [])
                + question.get("hiddenTestCases", [])
            )

            print(f"\n{question_id}: {solution['title']}")

            results = test_solution(
                language,
                solution["sourceCode"],
                test_cases
            )

            for status, details in results:
                print(f"  {status}")

                if details:
                    print(f"  {details}")

                total_tests += 1

                if status.endswith("PASS"):
                    total_pass += 1
                else:
                    total_fail += 1

    print("\n========== FINAL SUMMARY ==========")
    print("Total tests:", total_tests)
    print("Passed:", total_pass)
    print("Failed:", total_fail)

    if total_fail == 0:
        print("\nALL TESTS PASSED!")
    else:
        print("\nSOME TESTS NEED FIXING.")


if __name__ == "__main__":
    main()
