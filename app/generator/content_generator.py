def generate_resume_suggestions(missing_skills: list) -> list:
    suggestions = []

    for skill in missing_skills:
        suggestions.append(
            f"Consider adding hands-on experience or projects involving {skill} to your resume."
        )

    if not suggestions:
        suggestions.append("Your resume already matches the core job requirements well.")

    return suggestions


def generate_cover_letter(role: str, matched_skills: list, missing_skills: list) -> str:
    cover_letter = f"""
Dear Hiring Manager,

I am writing to apply for the {role} position. I have strong experience in
{', '.join(matched_skills)}, which closely aligns with your requirements.

I am actively improving my skills in {', '.join(missing_skills)} and am eager
to contribute to your team while continuing to grow professionally.

Thank you for considering my application.

Best regards,
[Your Name]
"""
    return cover_letter.strip()

