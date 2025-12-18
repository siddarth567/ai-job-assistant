from fastapi import FastAPI, UploadFile, File
from app.resume.parser import extract_text_from_pdf
from app.jd.analyzer import analyze_job_description
from app.resume.matcher import match_resume_to_jd
from app.core.skill_extractor import extract_skills
from app.core.skill_matcher import match_skills
from app.core.recommender import generate_recommendations
from fastapi.middleware.cors import CORSMiddleware
from app.api.schemas import RecommendationRequest
from app.core.section_scorer import calculate_section_scores
from app.api.schemas import RecommendationRequest

app = FastAPI(title="AI Job Assistant API")

app.add_middleware(
    CORSMiddleware,
    allow_origins=["http://localhost:5173"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)


@app.post("/upload-resume")
async def upload_resume(file: UploadFile = File(...)):
    if not file.filename.endswith(".pdf"):
        return {"error": "Only PDF resumes supported"}

    contents = await file.read()
    text = extract_text_from_pdf(contents)
    return {"resume_text": text[:1000]}

@app.post("/analyze-jd")
async def analyze_jd(jd: str):
    return analyze_job_description(jd)

@app.post("/match-resume")
async def match_resume(resume_text: str, jd_text: str):
    return match_resume_to_jd(resume_text, jd_text)

@app.post("/match-skills")
def match_resume_jd(resume_text: str, jd_text: str):
    resume_skills = extract_skills(resume_text)
    jd_skills = extract_skills(jd_text)

    return match_skills(resume_skills, jd_skills)

@app.post("/resume-recommendations")
def resume_recommendations(req: RecommendationRequest):
    resume_skills = extract_skills(req.resume_text)
    jd_skills = extract_skills(req.jd_text)

    missing_skills = jd_skills - resume_skills

    return {
        "missing_skills": list(missing_skills),
        "recommendations": generate_recommendations(missing_skills),
    }

@app.post("/section-score")
def section_score(req: RecommendationRequest):
    return calculate_section_scores(req.resume_text, req.jd_text)

@app.get("/")
def health():
    return {"status": "ok", "service": "AI Job Assistant"}

