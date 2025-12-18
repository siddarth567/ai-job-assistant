import re

def extract_experience_years(text: str) -> int:
    matches = re.findall(r"(\d+)\+?\s+years?", text.lower())
    years = [int(y) for y in matches]
    return max(years) if years else 0

