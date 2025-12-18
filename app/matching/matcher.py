def calculate_fit_score(resume_text: str, jd_data: dict) -> dict:
    resume_text_lower = resume_text.lower()

    required_skills = jd_data.get("mandatory_skills", [])
    matched_skills = []
    missing_skills = []

    for skill in required_skills:
        if skill.lower() in resume_text_lower:
            matched_skills.append(skill)
        else:
            missing_skills.append(skill)

    if required_skills:
        fit_score = int((len(matched_skills) / len(required_skills)) * 100)
    else:
        fit_score = 0

    return {
        "fit_score": fit_score,
        "matched_skills": matched_skills,
        "missing_skills": missing_skills
    }

