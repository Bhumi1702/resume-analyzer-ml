from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.metrics.pairwise import cosine_similarity
import re


# -------------------------------
# SKILL LIST (EXPANDED 🔥)
# -------------------------------
SKILLS_DB = [
    "python", "java", "c++", "javascript", "html", "css",
    "machine learning", "ai", "data analytics", "sql",
    "django", "react", "node", "aws", "cloud",
    "spring boot", "mongodb", "git", "docker",
    "android", "kotlin", "flutter", "react native"
]


# -------------------------------
# EXTRACT SKILLS FROM TEXT (FIXED ✅)
# -------------------------------
def extract_skills_from_text(text):
    text = text.lower()
    found = []

    for skill in SKILLS_DB:
        # Exact word matching using regex
        pattern = r'\b' + re.escape(skill) + r'\b'
        if re.search(pattern, text):
            found.append(skill)

    return list(set(found))


# -------------------------------
# TEXT SIMILARITY (TF-IDF)
# -------------------------------
def text_similarity(resume_text, job_text):
    documents = [resume_text, job_text]

    vectorizer = TfidfVectorizer(stop_words='english')
    tfidf_matrix = vectorizer.fit_transform(documents)

    similarity = cosine_similarity(tfidf_matrix[0:1], tfidf_matrix[1:2])

    return similarity[0][0]


# -------------------------------
# FINAL MATCH SCORE (SMART 🔥)
# -------------------------------
def match_resume_to_job(resume_text, job_text):
    # TEXT SIMILARITY (40%)
    sim_score = text_similarity(resume_text, job_text)

    # SKILL MATCHING (60%)
    resume_skills = extract_skills_from_text(resume_text)
    job_skills = extract_skills_from_text(job_text)

    if len(job_skills) == 0:
        skill_score = 0
    else:
        matched = [s for s in job_skills if s in resume_skills]
        skill_score = len(matched) / len(job_skills)

    # FINAL SCORE
    final_score = (0.4 * sim_score + 0.6 * skill_score) * 100

    return round(final_score, 2)


# -------------------------------
# MISSING SKILLS (CORRECT ✅)
# -------------------------------
def find_missing_skills(resume_skills, job_text):
    job_skills = extract_skills_from_text(job_text)

    missing = [s for s in job_skills if s not in resume_skills]

    return missing