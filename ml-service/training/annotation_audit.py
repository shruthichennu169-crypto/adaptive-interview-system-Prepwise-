
"""
PREPWISE - STAGE 3.1
ANNOTATION AND ERROR AUDIT

Purpose:
1. Read the existing validation error-analysis report.
2. Discover its actual analysis sections and fields.
3. Count repeated missed and falsely predicted skill phrases.
4. Inspect partial-boundary mismatches where available.
5. Flag suspicious text for manual review.
6. Generate separate audit reports.

IMPORTANT:
- Does NOT modify the dataset.
- Does NOT modify the trained model.
- Does NOT modify predictions or the original error report.
- Does NOT access or tune the held-out test dataset.
- Uses Python standard libraries only.
"""

import csv
import json
import re
import sys
from collections import Counter, defaultdict
from datetime import datetime
from pathlib import Path


# ============================================================
# 1. PATHS AND SETTINGS
# ============================================================

BASE_DIR = Path(__file__).resolve().parents[1]

ERROR_REPORT = BASE_DIR / "evaluation" / "error_analysis_report.json"

ERRORS_JSONL = BASE_DIR / "evaluation" / "skill_extraction_errors.jsonl"

OUTPUT_DIR = BASE_DIR / "evaluation" / "annotation_audit"

OUTPUT_JSON = OUTPUT_DIR / "annotation_audit_report.json"
OUTPUT_CSV = OUTPUT_DIR / "phrase_frequency.csv"
OUTPUT_SECTIONS_CSV = OUTPUT_DIR / "section_inventory.csv"
OUTPUT_TEXT = OUTPUT_DIR / "annotation_audit_summary.txt"

TOP_N = 100
SAMPLE_LIMIT = 5


# ============================================================
# 2. GENERAL HELPERS
# ============================================================

def print_line():
    print("=" * 75)


def normalize_phrase(value):
    """Normalize a phrase for frequency comparison."""

    if not isinstance(value, str):
        return ""

    value = value.strip()
    value = re.sub(r"\s+", " ", value)

    return value.casefold()


def safe_text(value):
    """Convert values safely into readable text."""

    if value is None:
        return ""

    if isinstance(value, (str, int, float, bool)):
        return str(value)

    return json.dumps(value, ensure_ascii=False)


def load_json(path):
    """Load JSON without modifying the source."""

    if not path.exists():
        raise FileNotFoundError(
            f"Required file not found:\n{path}"
        )

    with path.open("r", encoding="utf-8-sig") as file:
        return json.load(file)


def write_json(path, data):
    """Write an independent JSON report."""

    with path.open("w", encoding="utf-8") as file:
        json.dump(
            data,
            file,
            indent=4,
            ensure_ascii=False
        )


def write_csv(path, headers, rows):
    """Write a CSV report."""

    with path.open(
        "w",
        encoding="utf-8-sig",
        newline=""
    ) as file:

        writer = csv.DictWriter(
            file,
            fieldnames=headers
        )

        writer.writeheader()
        writer.writerows(rows)


# ============================================================
# 3. DISCOVER REPORT STRUCTURE
# ============================================================

def discover_structure(data):
    """
    Discover nested dictionaries, arrays and their fields.

    This avoids assuming that every report uses the same
    field names or section names.
    """

    inventory = []

    def walk(obj, path="root"):

        if isinstance(obj, dict):

            inventory.append({
                "path": path,
                "type": "object",
                "item_count": len(obj),
                "fields": ", ".join(
                    str(key) for key in obj.keys()
                )
            })

            for key, value in obj.items():
                walk(value, f"{path}.{key}")

        elif isinstance(obj, list):

            field_names = set()

            for item in obj[:20]:
                if isinstance(item, dict):
                    field_names.update(item.keys())

            inventory.append({
                "path": path,
                "type": "array",
                "item_count": len(obj),
                "fields": ", ".join(
                    sorted(str(x) for x in field_names)
                )
            })

            # Inspect only the first few items for structure.
            for index, item in enumerate(obj[:3]):
                walk(item, f"{path}[{index}]")

    walk(data)

    return inventory


# ============================================================
# 4. IDENTIFY PHRASE FIELDS
# ============================================================

PHRASE_FIELD_NAMES = {
    "skill",
    "predicted_skill",
    "expected_skill",
    "reference_skill",
    "actual_skill",
    "missed_skill",
    "false_skill",
    "predicted_phrase",
    "expected_phrase",
    "reference_phrase",
    "entity",
    "entity_text",
    "predicted_entity",
    "expected_entity",
    "reference_entity",
    "text"
}


def is_phrase_field(field_name):
    """
    Identify fields likely to contain skill/entity phrases.

    Context and explanation fields are deliberately excluded.
    """

    key = str(field_name).strip().lower()

    if key in PHRASE_FIELD_NAMES:
        return True

    excluded = {
        "context",
        "description",
        "explanation",
        "error_type",
        "category",
        "status",
        "source",
        "file",
        "path"
    }

    if key in excluded:
        return False

    return (
        key.endswith("_skill")
        or key.endswith("_phrase")
        or key.endswith("_entity")
    )


def extract_phrase_fields(record):
    """Extract phrase-like fields from one record."""

    if not isinstance(record, dict):
        return {}

    result = {}

    for key, value in record.items():

        if is_phrase_field(key) and isinstance(value, str):

            value = value.strip()

            if value:
                result[key] = value

    return result


# ============================================================
# 5. SECTION-WISE PHRASE ANALYSIS
# ============================================================

def analyze_sections(data):
    """
    Analyze arrays under the report's analysis section.

    The script discovers sections dynamically.
    """

    analysis = data.get("analysis", {})

    if not isinstance(analysis, dict):
        analysis = {}

    section_results = {}
    phrase_rows = []

    for section_name, records in analysis.items():

        if not isinstance(records, list):
            continue

        section_counter = Counter()
        section_samples = defaultdict(list)

        valid_records = 0
        records_with_phrases = 0

        for record in records:

            valid_records += 1

            phrases = extract_phrase_fields(record)

            if not phrases:
                continue

            records_with_phrases += 1

            for field_name, phrase in phrases.items():

                normalized = normalize_phrase(phrase)

                if not normalized:
                    continue

                section_counter[normalized] += 1

                if len(section_samples[normalized]) < SAMPLE_LIMIT:
                    section_samples[normalized].append({
                        "phrase": phrase,
                        "field": field_name,
                        "resume_index": record.get("resume_index"),
                        "context": record.get("context", "")
                    })

        top_phrases = []

        for normalized, count in section_counter.most_common(TOP_N):

            examples = section_samples[normalized]

            display_phrase = (
                examples[0]["phrase"]
                if examples
                else normalized
            )

            top_phrases.append({
                "phrase": display_phrase,
                "normalized_phrase": normalized,
                "count": count,
                "examples": examples
            })

            phrase_rows.append({
                "section": section_name,
                "phrase": display_phrase,
                "normalized_phrase": normalized,
                "count": count
            })

        section_results[section_name] = {
            "total_records": valid_records,
            "records_with_phrase_fields": records_with_phrases,
            "unique_phrases": len(section_counter),
            "top_phrases": top_phrases
        }

    return section_results, phrase_rows


# ============================================================
# 6. PARTIAL BOUNDARY MATCH ANALYSIS
# ============================================================

def analyze_boundary_matches(data):
    """
    Find records with both expected/reference and predicted
    phrases, when such fields exist.

    This is a text comparison, not a judgment that either
    annotation or prediction is correct.
    """

    analysis = data.get("analysis", {})

    if not isinstance(analysis, dict):
        return []

    results = []

    expected_names = {
        "expected_skill",
        "reference_skill",
        "actual_skill",
        "expected_phrase",
        "reference_phrase",
        "expected_entity",
        "reference_entity"
    }

    predicted_names = {
        "predicted_skill",
        "predicted_phrase",
        "predicted_entity"
    }

    for section_name, records in analysis.items():

        if not isinstance(records, list):
            continue

        for record in records:

            if not isinstance(record, dict):
                continue

            expected = None
            predicted = None

            for key in expected_names:
                value = record.get(key)

                if isinstance(value, str) and value.strip():
                    expected = value.strip()
                    break

            for key in predicted_names:
                value = record.get(key)

                if isinstance(value, str) and value.strip():
                    predicted = value.strip()
                    break

            if not expected or not predicted:
                continue

            expected_norm = normalize_phrase(expected)
            predicted_norm = normalize_phrase(predicted)

            if expected_norm == predicted_norm:
                comparison = "same_normalized_text"

            elif (
                expected_norm in predicted_norm
                or predicted_norm in expected_norm
            ):
                comparison = "one_phrase_contains_the_other"

            else:
                comparison = "different_text"

            results.append({
                "section": section_name,
                "resume_index": record.get("resume_index"),
                "expected_phrase": expected,
                "predicted_phrase": predicted,
                "comparison": comparison,
                "context": record.get("context", "")
            })

    return results


# ============================================================
# 7. FLAG SUSPICIOUS TEXT FOR MANUAL REVIEW
# ============================================================

def inspect_phrase(phrase):
    """
    Identify possible data-quality warning signs.

    These are review flags only.
    They do NOT prove an annotation is incorrect.
    """

    flags = []

    phrase = phrase.strip()

    if not phrase:
        flags.append("empty_phrase")
        return flags

    if re.search(r"[,;:]\s*$", phrase):
        flags.append("ends_with_separator_or_colon")

    if re.search(r"[.!?]\s*$", phrase):
        flags.append("ends_with_sentence_punctuation")

    if re.search(r"^[^\w]+", phrase):
        flags.append("starts_with_special_characters")

    if re.search(r"\d", phrase):
        flags.append("contains_digit")

    if len(phrase) > 80:
        flags.append("unusually_long_phrase")

    if len(phrase.split()) >= 12:
        flags.append("many_words_in_phrase")

    if re.search(r"\s{2,}", phrase):
        flags.append("repeated_internal_whitespace")

    if re.search(
        r"(address|gmail\.com|hotmail\.com|"
        r"yahoo\.com|phone|salary:)",
        phrase,
        flags=re.IGNORECASE
    ):
        flags.append("possible_non_skill_information")

    if re.search(
        r"(skills|experience|education|"
        r"professional summary|personal details)$",
        phrase,
        flags=re.IGNORECASE
    ):
        flags.append("possible_resume_heading")

    return flags


def create_manual_review_list(section_results):
    """Create a review list from discovered phrase examples."""

    review_items = []

    for section_name, section_data in section_results.items():

        for item in section_data["top_phrases"]:

            phrase = item["phrase"]
            flags = inspect_phrase(phrase)

            if not flags:
                continue

            review_items.append({
                "section": section_name,
                "phrase": phrase,
                "frequency": item["count"],
                "review_flags": flags,
                "examples": item["examples"][:SAMPLE_LIMIT]
            })

    return review_items


# ============================================================
# 8. OPTIONAL JSONL ERROR FILE INSPECTION
# ============================================================

def inspect_errors_jsonl(path):
    """
    Inspect the existing JSONL error file, if available.

    Does not change or rewrite it.
    """

    result = {
        "file_exists": path.exists(),
        "records_read": 0,
        "invalid_json_lines": 0,
        "field_names": [],
        "record_type_counts": {},
        "sample_records": []
    }

    if not path.exists():
        return result

    fields = set()
    type_counter = Counter()

    with path.open("r", encoding="utf-8-sig") as file:

        for line_number, line in enumerate(file, start=1):

            line = line.strip()

            if not line:
                continue

            try:
                record = json.loads(line)

            except json.JSONDecodeError:
                result["invalid_json_lines"] += 1
                continue

            result["records_read"] += 1

            if isinstance(record, dict):

                fields.update(record.keys())

                error_type = (
                    record.get("error_type")
                    or record.get("type")
                    or record.get("category")
                    or "not_specified"
                )

                type_counter[str(error_type)] += 1

                if len(result["sample_records"]) < 5:
                    result["sample_records"].append({
                        "line_number": line_number,
                        "fields": list(record.keys()),
                        "sample": record
                    })

    result["field_names"] = sorted(
        str(field) for field in fields
    )

    result["record_type_counts"] = dict(type_counter)

    return result


# ============================================================
# 9. CREATE SUMMARY
# ============================================================

def create_summary(report, structure, section_results,
                   boundary_results, review_items, jsonl_info):

    metrics = report.get("metrics", {})

    lines = []

    lines.append("=" * 75)
    lines.append("PREPWISE - STAGE 3.1 ANNOTATION AUDIT")
    lines.append("=" * 75)

    lines.append("")
    lines.append("PROJECT INFORMATION")
    lines.append("-" * 75)

    lines.append(f"Project: {report.get('project', 'Not specified')}")
    lines.append(f"Model: {report.get('model', 'Not specified')}")
    lines.append(f"Split: {report.get('split', 'Not specified')}")

    lines.append("")
    lines.append("EXISTING VALIDATION METRICS")
    lines.append("-" * 75)

    metric_names = [
        "validation_resumes",
        "reference_entities",
        "predicted_entities",
        "true_positives",
        "false_positives",
        "false_negatives",
        "precision",
        "recall",
        "f1",
        "partial_boundary_match_count",
        "invalid_reference_bio_transitions",
        "invalid_prediction_bio_transitions",
        "words_without_subwords"
    ]

    for name in metric_names:

        if name in metrics:
            lines.append(f"{name}: {metrics[name]}")

    lines.append("")
    lines.append("DISCOVERED ANALYSIS SECTIONS")
    lines.append("-" * 75)

    if section_results:

        for name, result in section_results.items():

            lines.append(f"\nSection: {name}")
            lines.append(
                f"Records: {result['total_records']}"
            )
            lines.append(
                f"Records with phrases: "
                f"{result['records_with_phrase_fields']}"
            )
            lines.append(
                f"Unique phrases: {result['unique_phrases']}"
            )

            lines.append("Most frequent phrases:")

            for item in result["top_phrases"][:10]:
                lines.append(
                    f"  {item['count']:>5} | {item['phrase']}"
                )

    else:
        lines.append("No phrase-list sections were discovered.")

    lines.append("")
    lines.append("BOUNDARY COMPARISON")
    lines.append("-" * 75)

    lines.append(
        f"Records with both expected and predicted phrases: "
        f"{len(boundary_results)}"
    )

    boundary_counter = Counter(
        item["comparison"] for item in boundary_results
    )

    for name, count in boundary_counter.items():
        lines.append(f"{name}: {count}")

    lines.append("")
    lines.append("MANUAL REVIEW FLAGS")
    lines.append("-" * 75)

    lines.append(
        f"Phrase entries flagged for manual review: "
        f"{len(review_items)}"
    )

    for item in review_items[:30]:

        lines.append(
            f"\n[{item['section']}] "
            f"{item['phrase']} "
            f"(frequency: {item['frequency']})"
        )

        lines.append(
            "  Flags: " + ", ".join(item["review_flags"])
        )

    lines.append("")
    lines.append("OPTIONAL ERROR JSONL FILE")
    lines.append("-" * 75)

    lines.append(
        f"File exists: {jsonl_info['file_exists']}"
    )

    lines.append(
        f"Records read: {jsonl_info['records_read']}"
    )

    lines.append(
        f"Invalid JSON lines: {jsonl_info['invalid_json_lines']}"
    )

    lines.append("")
    lines.append("IMPORTANT INTERPRETATION")
    lines.append("-" * 75)

    lines.append(
        "These results are diagnostic flags, not automatic proof "
        "of incorrect annotations."
    )

    lines.append(
        "A phrase can be a valid skill even if it contains punctuation "
        "or digits."
    )

    lines.append(
        "Review the original resume context before changing any labels."
    )

    lines.append(
        "The validation set must not be silently modified during this audit."
    )

    lines.append("")
    lines.append("AUDIT OUTPUTS")
    lines.append("-" * 75)

    lines.append(str(OUTPUT_JSON))
    lines.append(str(OUTPUT_CSV))
    lines.append(str(OUTPUT_SECTIONS_CSV))
    lines.append(str(OUTPUT_TEXT))

    lines.append("")
    lines.append("=" * 75)

    return "\n".join(lines)


# ============================================================
# 10. MAIN
# ============================================================

def main():

    print_line()
    print("PREPWISE - STAGE 3.1 ANNOTATION AUDIT")
    print_line()

    print("\nChecking input files...")

    print(f"Project directory: {BASE_DIR}")
    print(f"Error report: {ERROR_REPORT}")

    if not ERROR_REPORT.exists():
        print("\nERROR: Existing error-analysis report was not found.")
        print("Expected location:")
        print(ERROR_REPORT)
        sys.exit(1)

    OUTPUT_DIR.mkdir(
        parents=True,
        exist_ok=True
    )

    # --------------------------------------------------------
    # Load existing report
    # --------------------------------------------------------

    print("\nLoading existing validation error report...")

    report = load_json(ERROR_REPORT)

    if not isinstance(report, dict):
        raise ValueError(
            "The error-analysis report must contain a JSON object."
        )

    if report.get("split") != "validation":
        raise ValueError(
            "Safety check failed: expected a validation report. "
            "This audit must not operate on the held-out test report."
        )

    metrics = report.get("metrics", {})

    if not isinstance(metrics, dict):
        metrics = {}

    print("Validation report loaded successfully.")

    # --------------------------------------------------------
    # Discover structure
    # --------------------------------------------------------

    print("\nDiscovering report structure...")

    structure = discover_structure(report)

    print(f"Structure entries discovered: {len(structure)}")

    # --------------------------------------------------------
    # Analyze phrase sections
    # --------------------------------------------------------

    print("\nAnalyzing skill phrases and error sections...")

    section_results, phrase_rows = analyze_sections(report)

    print(f"Analysis sections discovered: {len(section_results)}")
    print(f"Phrase frequency rows: {len(phrase_rows)}")

    # --------------------------------------------------------
    # Boundary comparisons
    # --------------------------------------------------------

    print("\nInspecting expected-versus-predicted phrases...")

    boundary_results = analyze_boundary_matches(report)

    print(
        f"Boundary comparison records: {len(boundary_results)}"
    )

    # --------------------------------------------------------
    # Manual review flags
    # --------------------------------------------------------

    print("\nChecking possible annotation review flags...")

    review_items = create_manual_review_list(section_results)

    print(
        f"Entries flagged for review: {len(review_items)}"
    )

    # --------------------------------------------------------
    # Optional JSONL inspection
    # --------------------------------------------------------

    print("\nInspecting existing JSONL error file...")

    jsonl_info = inspect_errors_jsonl(ERRORS_JSONL)

    if jsonl_info["file_exists"]:
        print(
            f"JSONL records read: {jsonl_info['records_read']}"
        )
    else:
        print("Optional JSONL file not found. Continuing with JSON report.")

    # --------------------------------------------------------
    # Prepare final report
    # --------------------------------------------------------

    audit_report = {
        "project": "PrepWise",
        "stage": "3.1",
        "audit_name": "Annotation and Error Audit",
        "created_at": datetime.now().isoformat(timespec="seconds"),
        "source_report": str(ERROR_REPORT),
        "source_split": report.get("split"),
        "original_validation_metrics": metrics,
        "report_structure": structure,
        "section_analysis": section_results,
        "phrase_frequency": phrase_rows,
        "boundary_comparisons": boundary_results,
        "manual_review_flags": review_items,
        "optional_jsonl_inspection": jsonl_info,
        "safety": {
            "original_report_modified": False,
            "dataset_modified": False,
            "model_modified": False,
            "training_performed": False,
            "test_split_used": False
        }
    }

    # --------------------------------------------------------
    # Save JSON
    # --------------------------------------------------------

    print("\nSaving audit JSON...")

    write_json(
        OUTPUT_JSON,
        audit_report
    )

    # --------------------------------------------------------
    # Save phrase frequency CSV
    # --------------------------------------------------------

    print("Saving phrase frequency CSV...")

    phrase_rows.sort(
        key=lambda item: (
            item["section"],
            -item["count"],
            item["phrase"].casefold()
        )
    )

    write_csv(
        OUTPUT_CSV,
        [
            "section",
            "phrase",
            "normalized_phrase",
            "count"
        ],
        phrase_rows
    )

    # --------------------------------------------------------
    # Save section inventory CSV
    # --------------------------------------------------------

    print("Saving report structure CSV...")

    write_csv(
        OUTPUT_SECTIONS_CSV,
        [
            "path",
            "type",
            "item_count",
            "fields"
        ],
        structure
    )

    # --------------------------------------------------------
    # Save text summary
    # --------------------------------------------------------

    print("Generating readable summary...")

    summary = create_summary(
        report,
        structure,
        section_results,
        boundary_results,
        review_items,
        jsonl_info
    )

    with OUTPUT_TEXT.open(
        "w",
        encoding="utf-8"
    ) as file:

        file.write(summary)

    # --------------------------------------------------------
    # Final status
    # --------------------------------------------------------

    print("\n")
    print_line()
    print("ANNOTATION AUDIT COMPLETED")
    print_line()

    print(f"\nAnalysis sections: {len(section_results)}")
    print(f"Phrase frequency entries: {len(phrase_rows)}")
    print(f"Boundary comparisons: {len(boundary_results)}")
    print(f"Manual review flags: {len(review_items)}")

    print("\nGenerated files:")

    print(f"1. {OUTPUT_JSON}")
    print(f"2. {OUTPUT_CSV}")
    print(f"3. {OUTPUT_SECTIONS_CSV}")
    print(f"4. {OUTPUT_TEXT}")

    print("\nSafety verification:")
    print("Original dataset: NOT MODIFIED")
    print("Trained model: NOT MODIFIED")
    print("Training: NOT RUN")
    print("Test split: NOT USED")

    print("\nOpen the summary file to inspect the results:")
    print(OUTPUT_TEXT)

    print_line()


if __name__ == "__main__":

    try:
        main()

    except Exception as error:

        print("\nAUDIT FAILED")
        print_line()
        print(f"Error: {error}")
        print_line()

        raise
