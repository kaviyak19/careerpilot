import re

KNOWN_SKILLS = [
    "python", "java", "c++", "c#", "javascript", "sql", "mysql", "postgresql",
    "django", "flask", "html", "css", "react", "git", "github", "linux",
    "windows", "networking", "aws", "azure", "cloud", "docker", "excel",
    "power bi", "tableau", "api", "rest", "oop", "data structures",
    "machine learning", "ai", "communication", "teamwork", "problem solving",
    "banking", "kyc", "business analysis", "requirements gathering",
]

def extract_skills(text):
    text = text.lower()
    found = set()
    for skill in KNOWN_SKILLS:
        pattern = r"(?<![a-z0-9])" + re.escape(skill) + r"(?![a-z0-9])"
        if re.search(pattern, text):
            found.add(skill)
    return found

def compare_skills(job_description, my_skills_text):
    required = extract_skills(job_description)
    mine = {s.strip().lower() for s in my_skills_text.split(",") if s.strip()}
    matched = sorted(required & mine)
    missing = sorted(required - mine)
    return matched, missing