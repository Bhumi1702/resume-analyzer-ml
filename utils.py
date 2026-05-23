# -------------------------------
# WORD COUNT (KEEP - useful)
# -------------------------------
def word_count(text):
    return len(text.split())


# -------------------------------
# SKILL EXTRACTION
# -------------------------------
def extract_skills(text):
    skills_list = [
        "python", "java", "c++", "javascript", "html", "css",
        "machine learning", "ai", "data analytics", "sql",
        "django", "react", "node", "aws", "cloud",
        "spring boot", "mongodb", "git", "docker"
    ]

    text = text.lower()
    found_skills = []

    for skill in skills_list:
        if skill in text:
            found_skills.append(skill)

    return list(set(found_skills))


# -------------------------------
# RESUME SCORE
# -------------------------------
def resume_score(text):
    score = 0
    text = text.lower()

    if "project" in text:
        score += 20
    if "experience" in text:
        score += 20
    if "skill" in text:
        score += 20
    if "education" in text:
        score += 20
    if "certification" in text:
        score += 20

    return score


# -------------------------------
# RESUME FEEDBACK / SUGGESTIONS
# -------------------------------
def get_resume_feedback(text):
    suggestions = []
    text = text.lower()

    if "project" not in text:
        suggestions.append("Add projects section")

    if "github" not in text:
        suggestions.append("Add GitHub profile")

    if "experience" not in text:
        suggestions.append("Add experience section")

    if "skill" not in text:
        suggestions.append("Add skills section")

    if "education" not in text:
        suggestions.append("Add education details")

    if len(text) < 300:
        suggestions.append("Resume content is too short")

    return suggestions