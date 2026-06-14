import fitz

skills_db = [
    "python",
    "sql",
    "machine learning",
    "deep learning",
    "mongodb",
    "power bi",
    "tensorflow",
    "nlp",
    "fastapi"
]

def extract_text(pdf_path):
    text = ""

    pdf = fitz.open(pdf_path)

    for page in pdf:
        text += page.get_text()

    return text


def extract_skills(text):
    found = []

    text = text.lower()

    for skill in skills_db:
        if skill in text:
            found.append(skill)

    return found