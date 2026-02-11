import re

SKILL_BANK = {
    # Analytics
    "sql", "excel", "pivot tables", "vlookup", "xlookup", "power bi", "tableau",
    "python", "pandas", "numpy", "statistics", "eda", "dashboards", "kpi", "reporting",
    "a/b testing", "data cleaning", "data visualization",

    # ML / NLP basics
    "machine learning", "classification", "regression", "nlp", "embeddings", "cosine similarity",

    # Cloud / tools
    "aws", "gcp", "azure", "docker", "git",

    # Domain
    "fraud detection", "financial analytics"
}

def extract_skills(text: str) -> set[str]:
    text = text.lower()
    found = set()

    for skill in SKILL_BANK:
        # word boundary-ish match (handles skills with spaces too)
        pattern = r"\b" + re.escape(skill) + r"\b"
        if re.search(pattern, text):
            found.add(skill)

    return found

def skill_gap(job_skills: set[str], resume_skills: set[str]) -> dict:
    matched = sorted(job_skills.intersection(resume_skills))
    missing = sorted(job_skills.difference(resume_skills))

    coverage = 0.0
    if len(job_skills) > 0:
        coverage = len(matched) / len(job_skills)

    return {
        "matched": matched,
        "missing": missing,
        "coverage": coverage
    }

def recommendations(missing: list[str]) -> list[str]:
    recs = []
    for s in missing[:8]:
        recs.append(f"Add a bullet showing proof of {s} (project, metric, or tool used).")
    return recs
