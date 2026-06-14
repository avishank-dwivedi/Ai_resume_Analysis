from fastapi import FastAPI, UploadFile, File, Form
from resume_parser import extract_text, extract_skills
from ats_score import calculate_score, find_missing_skills
from llm_feedback import generate_feedback
from mongo_db import collection

import shutil
import os

app = FastAPI()

UPLOAD_DIR = "uploads"
os.makedirs(UPLOAD_DIR, exist_ok=True)


@app.get("/")
def home():
    return {
        "message": "AI Resume Analyzer API Running"
    }


@app.post("/analyze-resume")
async def analyze_resume(
    file: UploadFile = File(...),
    job_description: str = Form(...)
):

    file_path = os.path.join(
        UPLOAD_DIR,
        file.filename
    )

    with open(file_path, "wb") as buffer:
        shutil.copyfileobj(
            file.file,
            buffer
        )

    resume_text = extract_text(file_path)

    skills = extract_skills(resume_text)

    required_skills = extract_skills(
    job_description
)
    

    matched_skills = []

    for skill in required_skills:
        if skill.lower() in skills:
            matched_skills.append(skill)

    score = round(
        (len(matched_skills) / len(required_skills)) * 100,
    2
    )

    missing = find_missing_skills(
            skills,
            required_skills
    )
    missing = find_missing_skills(
    skills,
    required_skills
    )

    feedback = generate_feedback(
        resume_text
    )

    collection.insert_one({
        "filename": file.filename,
        "skills": skills,
        "ats_score": score,
        "missing_skills": missing,
        "feedback": feedback
    })

    return {
    "skills": skills,
    "matched_skills": matched_skills,
    "ats_score": score,
    "missing_skills": missing,
    "feedback": feedback
}
    matched_skills = []

    for skill in required_skills:
        if skill.lower() in skills:
          matched_skills.append(skill)