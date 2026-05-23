import streamlit as st
from PyPDF2 import PdfReader
from utils import word_count, extract_skills, resume_score, get_resume_feedback
from job_matcher import match_resume_to_job, find_missing_skills

# -------------------------------
# PAGE CONFIG (NEW ✨)
# -------------------------------
st.set_page_config(page_title="AI Resume Analyzer", page_icon="📄", layout="centered")

# -------------------------------
# TITLE
# -------------------------------
st.title("📄 AI Resume Analyzer & Suggester")
st.write("Upload your resume and get AI-powered insights")

# -------------------------------
# FILE UPLOAD
# -------------------------------
uploaded_file = st.file_uploader("Upload your resume", type=["txt", "pdf"])

# -------------------------------
# TEXT EXTRACTION FUNCTION
# -------------------------------
def extract_text(file):
    try:
        if file.type == "application/pdf":
            reader = PdfReader(file)
            text = ""
            for page in reader.pages:
                page_text = page.extract_text()
                if page_text:
                    text += page_text
            return text
        else:
            return file.read().decode("utf-8")
    except Exception:
        return ""

# -------------------------------
# MAIN LOGIC
# -------------------------------
if uploaded_file is not None:
    text = extract_text(uploaded_file)

    if not text or len(text.strip()) == 0:
        st.error("❌ Could not extract text from file")
    else:
        st.success("✅ Resume processed successfully!")

        # -------------------------------
        # WORD COUNT
        # -------------------------------
        st.subheader("📊 Word Count")
        st.write(word_count(text))

        # -------------------------------
        # SKILLS
        # -------------------------------
        st.subheader("🧠 Extracted Skills")
        skills = extract_skills(text)

        if skills:
            st.write(", ".join(skills))
        else:
            st.warning("No major skills detected")

        # -------------------------------
        # RESUME SCORE (WITH PROGRESS BAR 🔥)
        # -------------------------------
        st.subheader("📊 Resume Score")
        score = resume_score(text)
        st.progress(score / 100)
        st.write(f"{score} / 100")

        # -------------------------------
        # FEEDBACK
        # -------------------------------
        st.subheader("💡 Suggestions to Improve")
        feedback = get_resume_feedback(text)

        if feedback:
            for f in feedback:
                st.write("✔️ " + f)
        else:
            st.success("🎉 Your resume looks strong!")

        # -------------------------------
        # JOB MATCHING (NEW 🔥🔥🔥)
        # -------------------------------
        st.subheader("💼 Job Description Matching")

        job_text = st.text_area("Paste Job Description here")

        if job_text:
            match_score = match_resume_to_job(text, job_text)

            st.write(f"🎯 Match Score: {match_score}%")
            st.progress(min(int(match_score), 100))

            missing = find_missing_skills(skills, job_text)

            st.subheader("⚠️ Missing Skills")

            if missing:
                st.write(", ".join(missing))
            else:
                st.success("✅ You match all key skills!")