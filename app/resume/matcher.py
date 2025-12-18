SKILLS_DB = [
    "python", "sql", "databricks", "aws", "airflow",
    "kafka", "spark", "docker", "kubernetes", "ci/cd"
]

def extract_skills(text: str):
    text = text.lower()
    return {skill for skill in SKILLS_DB if skill in text}

def match_resume_to_jd(resume_text: str, jd_text: str):
    resume_skills = extract_skills(resume_text)
    jd_skills = extract_skills(jd_text)

    matched = resume_skills & jd_skills
    missing = jd_skills - resume_skills

    score = int((len(matched) / max(len(jd_skills), 1)) * 100)

    return {
        "match_score": score,
        "strong_skills": list(matched),
        "missing_skills": list(missing)
    }

