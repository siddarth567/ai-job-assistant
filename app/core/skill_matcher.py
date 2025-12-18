def match_skills(resume_skills: set, jd_skills: set) -> dict:
    matched = resume_skills & jd_skills
    missing = jd_skills - resume_skills

    score = round((len(matched) / max(len(jd_skills), 1)) * 100, 2)

    return {
        "matched_skills": list(matched),
        "missing_skills": list(missing),
        "match_score": score
    }

