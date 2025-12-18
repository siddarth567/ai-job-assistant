import json

def analyze_job_description(jd_text: str) -> dict:
    """
    Mock AI: Simulates structured extraction from a job description.
    """

    # Very simple mock logic
    # You can expand this later with more sophisticated parsing
    if "Data Engineer" in jd_text:
        role = "Data Engineer"
    elif "Data Analyst" in jd_text:
        role = "Data Analyst"
    else:
        role = "Unknown Role"

    mandatory_skills = []
    nice_to_have = []

    if "SQL" in jd_text:
        mandatory_skills.append("SQL")
    if "Databricks" in jd_text:
        mandatory_skills.append("Databricks")
    if "AWS" in jd_text:
        mandatory_skills.append("AWS")
    if "Python" in jd_text:
        nice_to_have.append("Python")
    if "CI/CD" in jd_text:
        nice_to_have.append("CI/CD")

    # Simple experience extractor
    import re
    match = re.search(r'(\d\+?\s*years)', jd_text)
    experience = match.group(1) if match else "Not specified"

    # Return structured JSON
    return {
        "role": role,
        "mandatory_skills": mandatory_skills,
        "experience": experience,
        "nice_to_have": nice_to_have
    }

