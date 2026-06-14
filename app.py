import streamlit as st
import requests

st.set_page_config(
    page_title="AI Resume Analyzer",
    layout="wide"
)

st.title("🤖 AI Resume Analyzer & ATS Scorer")

st.subheader("📋 Job Description")

jd = st.text_area(
    "Paste Job Description",
    height=200
)

uploaded_file = st.file_uploader(
    "📄 Upload Resume",
    type=["pdf"]
)

if st.button("🚀 Analyze Resume"):

    if not jd:
        st.warning("Please enter Job Description")
        st.stop()

    if uploaded_file is None:
        st.warning("Please upload a resume")
        st.stop()

    files = {
        "file": (
            uploaded_file.name,
            uploaded_file,
            "application/pdf"
        )
    }

    form_data = {
        "job_description": jd
    }

    with st.spinner("Analyzing Resume..."):

        response = requests.post(
            "http://127.0.0.1:8000/analyze-resume",
            files=files,
            data=form_data
        )

        data = response.json()

    st.success("✅ Analysis Complete")

    col1, col2 = st.columns(2)

    with col1:
        st.metric(
            "ATS Score",
            f"{data['ats_score']}%"
        )

    with col2:
        st.metric(
            "Skills Found",
            len(data["skills"])
        )

    st.subheader("🟢 Skills Found")

    for skill in data["skills"]:
        st.success(skill)

    st.subheader("🔴 Missing Skills")

    for skill in data["missing_skills"]:
        st.error(skill)

    st.subheader("💡 AI Feedback")

    st.info(data["feedback"])