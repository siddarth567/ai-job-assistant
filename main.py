from app.resume.reader import extract_text_from_resume
from app.jd.analyzer import analyze_job_description
from app.matching.matcher import calculate_fit_score
from app.generator.content_generator import (
    generate_resume_suggestions,
    generate_cover_letter
)

if __name__ == "__main__":
    # 1️⃣ Resume
    resume_text = extract_text_from_resume("data/resumes/resume.pdf")

    # 2️⃣ Job Description
    jd = """
    We are looking for a Data Engineer with 3+ years of experience.
    Skills required: SQL, Databricks, AWS.
    Nice to have: Python, CI/CD pipelines.
    """
    jd_data = analyze_job_description(jd)

    # 3️⃣ Matching
    match_result = calculate_fit_score(resume_text, jd_data)

    # 4️⃣ Suggestions & Cover Letter
    suggestions = generate_resume_suggestions(match_result["missing_skills"])
    cover_letter = generate_cover_letter(
        jd_data["role"],
        match_result["matched_skills"],
        match_result["missing_skills"]
    )

    print("\nFIT SCORE:", match_result["fit_score"])
    print("\nRESUME SUGGESTIONS:")
    for s in suggestions:
        print("-", s)

    print("\nCOVER LETTER:\n")
    print(cover_letter)

