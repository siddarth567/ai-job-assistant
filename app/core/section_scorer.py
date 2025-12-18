from app.core.skill_matcher import match_skills
from app.core.experience_extractor import extract_experience_years
from app.core.tool_extractor import extract_tools
from app.core.skill_extractor import extract_skills

def calculate_section_scores(resume_text, jd_text):
    # Skills
    skill_result = match_skills(
        extract_skills(resume_text),
        extract_skills(jd_text)
    )
    skill_score = skill_result["match_score"]

    # Experience
    resume_exp = extract_experience_years(resume_text)
    jd_exp = extract_experience_years(jd_text)
    exp_score = min(resume_exp / max(jd_exp, 1), 1) * 100

    # Tools
    resume_tools = extract_tools(resume_text)
    jd_tools = extract_tools(jd_text)
    tool_score = (
        len(resume_tools & jd_tools) / max(len(jd_tools), 1)
    ) * 100

    final_score = round(
        (skill_score * 0.5) +
        (exp_score * 0.3) +
        (tool_score * 0.2),
        2
    )

    return {
        "skill_score": round(skill_score, 2),
        "experience_score": round(exp_score, 2),
        "tool_score": round(tool_score, 2),
        "final_score": final_score
    }

