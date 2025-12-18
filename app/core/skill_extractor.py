from app.core.skills import SKILL_MAP
from app.core.text_utils import normalize

def extract_skills(text: str) -> set:
    text = normalize(text)
    found = set()

    for skill, aliases in SKILL_MAP.items():
        for alias in aliases:
            if alias in text:
                found.add(skill)
                break

    return found

