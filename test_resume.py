from resume_parser import extract_text, extract_skills
from ats_score import calculate_score, find_missing_skills

resume_text = extract_text(
    r"C:\Users\Welcome\Downloads\Avishank_Dwivedi_FlowCV_Resume_2026-06-03 (3).pdf"
)

skills = extract_skills(resume_text)

print("Skills Found:")
print(skills)

job_description = """
Looking for Python, Machine Learning,
NLP, FastAPI, MongoDB and Deep Learning skills.
"""

required_skills = [
    "python",
    "machine learning",
    "nlp",
    "fastapi",
    "mongodb",
    "deep learning"
]

score = calculate_score(resume_text, job_description)
missing = find_missing_skills(skills, required_skills)

print("\nATS Score:")
print(score)

print("\nMissing Skills:")
print(missing)