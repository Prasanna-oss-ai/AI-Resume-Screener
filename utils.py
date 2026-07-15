import pdfplumber
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.metrics.pairwise import cosine_similarity

skills_db = [
    "python",
    "sql",
    "mongodb",
    "flask",
    "html",
    "css",
    "javascript",
    "machine learning",
    "power bi"
]

def extract_text(pdf_path):
    text = ""

    with pdfplumber.open(pdf_path) as pdf:
        for page in pdf.pages:
            page_text = page.extract_text()

            if page_text:
                text += page_text

    return text


def extract_skills(text):
    found_skills = []

    for skill in skills_db:
        if skill.lower() in text.lower():
            found_skills.append(skill)

    return found_skills


def calculate_score(resume_text, job_description):
    docs = [resume_text, job_description]

    tfidf = TfidfVectorizer()
    matrix = tfidf.fit_transform(docs)

    score = cosine_similarity(
        matrix[0:1],
        matrix[1:2]
    )

    return round(score[0][0] * 100, 2)