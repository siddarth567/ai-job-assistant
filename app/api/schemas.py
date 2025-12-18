from pydantic import BaseModel
from typing import List

# -------- Job Description --------
class JobDescriptionResponse(BaseModel):
    required_skills: List[str]
    nice_to_have: List[str]


# -------- Resume Match --------
class ResumeMatchRequest(BaseModel):
    resume_text: str
    required_skills: List[str]


class ResumeMatchResponse(BaseModel):
    match_percentage: float
    matched_skills: List[str]
    missing_skills: List[str]

class RecommendationRequest(BaseModel):
    resume_text: str
    jd_text: str
