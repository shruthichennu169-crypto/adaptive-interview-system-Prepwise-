import json
from pathlib import Path

for filename in [
    "resources/dsa/learning-materials/strings.json",
    "frontend/public/data/dsa/learning-materials/strings.json"
]:
    path = Path(filename)
    data = json.loads(path.read_text(encoding="utf-8-sig"))

    for lesson in data["lessons"]:
        for language, implementation in lesson["implementations"].items():
            code = implementation["code"]

            if language == "C":
                code = code.replace('\\n"', '__C_NEWLINE__"')
                code = code.replace('\\n', '\n')
                code = code.replace('__C_NEWLINE__', '\\n')
            else:
                code = code.replace('\\n', '\n')

            implementation["code"] = code

    path.write_text(json.dumps(data, indent=2, ensure_ascii=False) + "\n", encoding="utf-8")
    print("Corrected:", filename)
