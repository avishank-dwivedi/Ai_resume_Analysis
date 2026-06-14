# AI Resume Analyzer & ATS Scorer

AI-powered Resume Analyzer built using FastAPI, MongoDB, NLP, Hugging Face Transformers, and Streamlit.

## Features

- Resume Upload
- Resume Parsing
- ATS Score Calculation
- Skill Extraction
- Missing Skill Detection
- AI Feedback using FLAN-T5
- MongoDB Integration
- Streamlit Dashboard

## Tech Stack

- Python
- FastAPI
- MongoDB
- Streamlit
- Hugging Face Transformers
- NLP
- TensorFlow

## Run

```bash
pip install -r requirements.txt
python -m uvicorn main:app --reload
streamlit run app.py
