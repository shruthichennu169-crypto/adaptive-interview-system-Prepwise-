
"""
PrepWise - Technical Skill Categorization

Stage 2 of the resume skill extraction pipeline.

Purpose:
1. Organize extracted technical skills into categories.
2. Normalize alternative skill names.
3. Remove duplicate skills.
4. Exclude known non-technical and generic predictions.
5. Preserve unknown potentially technical skills under
   Other Technical Skills.

This module does not modify or retrain DistilBERT.
"""

import re


# =========================================================
# TECHNICAL SKILL TAXONOMY
# Category -> Subcategory -> Canonical skills
# =========================================================

SKILL_TAXONOMY = {

    "AI/ML": {

        "Algorithms": [
            "Random Forest",
            "Logistic Regression",
            "Decision Tree",
            "Support Vector Machine",
            "K-Nearest Neighbors",
            "Naive Bayes",
            "XGBoost",
            "K-Means",
        ],

        "Data Processing": [
            "Data Preprocessing",
            "Feature Scaling",
            "SMOTE",
            "Data Pipeline",
            "One-Hot Encoding",
            "StandardScaler",
        ],

        "Deep Learning": [
            "ANN",
            "MLP",
            "LSTM",
            "Neural Networks",
            "CNN",
            "RNN",
            "Deep Learning",
        ],

        "Frameworks and Libraries": [
            "TensorFlow",
            "Scikit-learn",
            "PyTorch",
            "Keras",
            "NumPy",
            "Pandas",
        ],

    },

    "Programming Languages": {

        "Languages": [
            "Python",
            "Java",
            "C",
            "C++",
            "C#",
            "JavaScript",
            "TypeScript",
            "SQL",
            "PHP",
            "R",
        ],

    },

    "Data Structures and Algorithms": {

        "Core Concepts": [
            "Data Structures",
            "Algorithms",
            "Arrays",
            "Linked Lists",
            "Stacks",
            "Queues",
            "Trees",
            "Graphs",
            "Hash Tables",
            "Dynamic Programming",
            "Searching",
            "Sorting",
        ],

    },

    "Web Development": {

        "Frontend": [
            "HTML",
            "CSS",
            "React",
            "Angular",
            "Vue.js",
            "Bootstrap",
            "Tailwind CSS",
        ],

        "Backend": [
            "Node.js",
            "Express.js",
            "FastAPI",
            "Spring Boot",
            "Django",
            "Flask",
        ],

    },

    "Databases": {

        "Database Technologies": [
            "MySQL",
            "MongoDB",
            "PostgreSQL",
            "SQLite",
            "Oracle",
            "DBMS",
            "Redis",
        ],

    },

    "Cloud Computing": {

        "Cloud Platforms": [
            "AWS",
            "Microsoft Azure",
            "Google Cloud",
        ],

    },

    "Operating Systems": {

        "Operating Systems": [
            "Linux",
            "Windows",
            "Unix",
        ],

        "Linux Distributions": [
            "Red Hat",
            "Red Hat Enterprise Linux",
            "Ubuntu",
        ],

    },

    "Developer Tools": {

        "Version Control": [
            "Git",
            "GitHub",
            "GitLab",
        ],

        "Development Tools": [
            "Docker",
            "Kubernetes",
            "Jira",
            "VS Code",
            "Postman",
            "Maven",
            "Gradle",
        ],

    },

}


# =========================================================
# ALTERNATIVE SKILL NAMES
# Alias -> Canonical name
# =========================================================

ALIASES = {

    "reactjs": "React",
    "react js": "React",

    "nodejs": "Node.js",
    "node js": "Node.js",

    "expressjs": "Express.js",
    "express js": "Express.js",

    "scikit learn": "Scikit-learn",
    "sklearn": "Scikit-learn",
    "sk learn": "Scikit-learn",

    "mlp": "MLP",
    "ann": "ANN",
    "cnn": "CNN",
    "rnn": "RNN",

    "js": "JavaScript",

    "c plus plus": "C++",

    "k nearest neighbors": "K-Nearest Neighbors",
    "knn": "K-Nearest Neighbors",

    "support vector machines": "Support Vector Machine",
    "svm": "Support Vector Machine",

    "standard scaler": "StandardScaler",
    "one hot encoding": "One-Hot Encoding",

    "aws cloud": "AWS",
    "amazon web services": "AWS",

    "azure": "Microsoft Azure",
    "gcp": "Google Cloud",
    "google cloud platform": "Google Cloud",

    "postgres": "PostgreSQL",

    "visual studio code": "VS Code",

    "data structure": "Data Structures",

    "redhat": "Red Hat",
    "red hat linux": "Red Hat",
    "rhel": "Red Hat Enterprise Linux",

}


# =========================================================
# KNOWN NON-TECHNICAL SKILLS
# =========================================================

NON_TECHNICAL_SKILLS = {

    "problem solving",
    "logical thinking",
    "communication",
    "teamwork",
    "leadership",
    "time management",
    "adaptability",
    "critical thinking",
    "creativity",
    "interpersonal skills",
    "career guidance",

}


# =========================================================
# INVALID OR INCOMPLETE GENERIC PREDICTIONS
# Exact matches only
# =========================================================

INVALID_GENERIC_SKILLS = {

    "data",
    "development",
    "technology",
    "software",
    "computer science",
    "technical skills",
    "skills",

    # Generic phrases
    "reliable solutions",
    "sustainable",
    "user experience",
    "usability",
    "analysis",
    "prediction",
    "temperature",
    "progress analytics",
    "classification metrics",
    "risk prediction",
    "software engineering",
    "cloud engineer",
    "cloud technologies",
    "web frameworks",
    "full-stack",
    "full stack",
    "product development",
    "edusk ill",
    "eduskill",
    "automation",
    "ui",
    "visualizations",
    "scaling",
    "pipeline",

}


# =========================================================
# CATEGORY HEADINGS
# These are not individual technical skills.
# =========================================================

CATEGORY_HEADINGS = {

    "operating systems",
    "programming languages",
    "web development",
    "cloud computing",
    "databases",
    "developer tools",
    "ai ml",
    "ai/ml",
    "data structures and algorithms",

}


# =========================================================
# NORMALIZATION
# =========================================================

def normalize_skill(skill):
    """Normalize a skill name for matching and deduplication."""

    skill = str(skill).strip().casefold()

    skill = re.sub(r"\s+", " ", skill)

    skill = skill.strip(" .,;:!?")

    return skill


# =========================================================
# BUILD SKILL LOOKUP
# =========================================================

def build_skill_lookup():
    """Build a normalized skill-to-category lookup."""

    lookup = {}

    for category, subcategories in SKILL_TAXONOMY.items():

        for subcategory, skills in subcategories.items():

            for skill in skills:

                key = normalize_skill(skill)

                lookup[key] = {
                    "canonical": skill,
                    "category": category,
                    "subcategory": subcategory,
                }

    # Add aliases only when their canonical skill exists.
    for alias, canonical in ALIASES.items():

        canonical_key = normalize_skill(canonical)

        if canonical_key in lookup:

            lookup[normalize_skill(alias)] = lookup[canonical_key]

    return lookup


SKILL_LOOKUP = build_skill_lookup()


# =========================================================
# CATEGORIZE SKILLS
# =========================================================

def categorize_skills(entities):
    """
    Organize extracted skills into categories.

    Known generic and non-technical phrases are removed.
    Recognized skills are mapped to the taxonomy.
    Unknown potentially technical skills are preserved.

    Confidence scores from DistilBERT are not modified.
    """

    categorized = {}
    seen = set()

    if not isinstance(entities, list):
        return []

    for entity in entities:

        if not isinstance(entity, dict):
            continue

        original_skill = entity.get("skill", "")

        if not isinstance(original_skill, str):
            continue

        key = normalize_skill(original_skill)

        if not key:
            continue

        # Remove known non-technical skills.
        if key in NON_TECHNICAL_SKILLS:
            continue

        # Remove generic and irrelevant predictions.
        if key in INVALID_GENERIC_SKILLS:
            continue

        # Remove category headings.
        if key in CATEGORY_HEADINGS:
            continue

        # Find the skill in the taxonomy.
        match = SKILL_LOOKUP.get(key)

        if match:

            canonical = match["canonical"]
            category = match["category"]
            subcategory = match["subcategory"]

        else:

            # Preserve unknown potentially technical skills.
            canonical = original_skill.strip()

            category = "Other Technical Skills"
            subcategory = "Uncategorized"

        # Remove duplicate canonical skills.
        canonical_key = normalize_skill(canonical)

        if canonical_key in seen:
            continue

        seen.add(canonical_key)

        categorized.setdefault(category, {})

        categorized[category].setdefault(
            subcategory,
            [],
        )

        # Preserve original entity fields and confidence.
        skill_result = {
            **entity,
            "skill": canonical,
        }

        categorized[category][subcategory].append(
            skill_result
        )

    # Convert dictionary into API-friendly list.
    result = []

    for category, subcategories in categorized.items():

        category_result = {
            "category": category,
            "subcategories": [],
        }

        for subcategory, skills in subcategories.items():

            category_result["subcategories"].append({
                "subcategory": subcategory,
                "skills": skills,
            })

        result.append(category_result)

    return result
