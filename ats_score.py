from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.metrics.pairwise import cosine_similarity

def calculate_score(resume_text, job_description):

    tfidf = TfidfVectorizer()

    matrix = tfidf.fit_transform(
        [resume_text, job_description]
    )

    similarity = cosine_similarity(
        matrix[0:1],
        matrix[1:2]
    )

    return round(
        similarity[0][0] * 100,
        2
    )
def find_missing_skills(found_skills, required_skills):

    missing = []

    for skill in required_skills:
        if skill.lower() not in found_skills:
            missing.append(skill)

    return missing