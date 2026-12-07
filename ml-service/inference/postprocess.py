
import re


# Exact resume section headings, not individual skills.
SECTION_HEADINGS = {
    "programming languages",
    "frontend",
    "front end",
    "backend",
    "back end",
    "database",
    "databases",
    "cloud",
    "machine learning",
    "technical skills",
    "skills",
    "tools",
    "technologies",
    "education",
    "projects",
    "certifications",
    "extracurricular activities",
    "career objective",
    "objective",
    "experience",
    "professional experience",
}


# Common standalone words that are not technical skills.
# Exact matching protects longer phrases such as
# "product development" and "heat index prediction".
NOISE_TERMS = {
    # Generic resume language
    "solid",
    "focus",
    "undergraduate",
    "reliable",
    "scalable",
    "intelligent",
    "solutions",
    "seeking",
    "experienced",
    "strong",
    "interest",
    "backed",
    "foundation",
    "apply",
    "growing",
    "impact",
    "continuous learning",
    "technical expertise",
    "live demo",
    "focused",
    "value",

    # Contact and profile information
    "email",
    "e-mail",
    "phone",
    "mobile",
    "contact",
    "linkedin",
    "linkedin.com",
    "github.com",

    # Generic standalone predictions
    "disease",
    "development",
    "tech",
    "science & engineering",
    "cs",
    "web",
    "digital",
    "challenge",
    "global",
    "certification",
    "virtual",
    "internship",
    "volunteer",
    "prism",
    "mentorship",
    "exposure",
    "smart",
    "supply",
    "waste",
    "recommendations",
    "tracking",
    "analyse",
    "patterns",
    "heat",
    "index",
    "models",
    "levels",
}


def clean_skill_name(skill):
    """Normalize whitespace and surrounding punctuation."""

    if not isinstance(skill, str):
        return ""

    skill = re.sub(r"\s+", " ", skill).strip()

    return skill.strip(".,;:!?| ")


def is_punctuation_only(skill):
    """Reject predictions containing no letters or numbers."""

    return not any(char.isalnum() for char in skill)


def is_contact_or_url(skill):
    """Reject contact details, URLs and email addresses."""

    patterns = [
        r"(?i)https?://",
        r"(?i)\bwww\.",
        r"(?i)[\w.+-]+@[\w.-]+\.[a-z]{2,}\b",
        r"\b\d{10}\b",
    ]

    return any(
        re.search(pattern, skill)
        for pattern in patterns
    )


def is_noise(skill):
    """Reject obvious non-skill predictions."""

    key = skill.casefold().strip()

    if key in SECTION_HEADINGS:
        return True

    if key in NOISE_TERMS:
        return True

    # Keep valid single-letter programming languages C and R.
    if len(key) == 1 and key not in {"c", "r"}:
        return True

    return False


def postprocess_skills(entities):
    """
    Clean extracted skill entities.

    - Remove empty predictions.
    - Remove punctuation-only predictions.
    - Remove contact details and URLs.
    - Remove exact resume headings.
    - Remove common standalone noise terms.
    - Remove duplicate skill predictions.
    - Preserve confidence scores and other entity fields.
    """

    cleaned_entities = []
    seen = set()

    for entity in entities:

        if not isinstance(entity, dict):
            continue

        skill = clean_skill_name(
            entity.get("skill", "")
        )

        if not skill:
            continue

        if is_punctuation_only(skill):
            continue

        if is_contact_or_url(skill):
            continue

        if is_noise(skill):
            continue

        key = skill.casefold()

        if key in seen:
            continue

        seen.add(key)

        cleaned_entities.append({
            **entity,
            "skill": skill,
        })

    return cleaned_entities
