import streamlit as st
import sys
import os

# Get absolute path to project root
ROOT_DIR = os.path.abspath(os.path.join(os.path.dirname(__file__), '..'))
sys.path.insert(0, ROOT_DIR)

from ml.recommendation import JobRecommender
from ml.skill_gap import SkillGapAnalyzer
from ml.resume_parser import ResumeParser
from ml.gemini_advisor import GeminiAdvisor
from ml.level_classifier import JobLevelClassifier

# Set GCP Credentials
GCP_KEY_PATH = os.path.join(ROOT_DIR, "dsaicapstone-d85bf7e785d6.json")
if os.path.exists(GCP_KEY_PATH):
    os.environ["GOOGLE_APPLICATION_CREDENTIALS"] = GCP_KEY_PATH

# Set page config
st.set_page_config(page_title="AI Job Advisor", layout="wide")

st.title("🚀 AI-Driven Job Recommendation & Skill Gap Analysis")
st.markdown("---")

# Initialize ML modules
@st.cache_resource
def init_modules():
    return {
        "recommender": JobRecommender(),
        "analyzer": SkillGapAnalyzer(),
        "parser": ResumeParser(skills_file=os.path.join(ROOT_DIR, "ml/skills_list.txt")),
        "advisor": GeminiAdvisor(),
        "classifier": JobLevelClassifier()
    }

modules = init_modules()

# Sidebar for Setup & Info
with st.sidebar:
    st.header("Setup Status")
    if not os.path.exists(os.path.join(ROOT_DIR, ".env")):
        st.warning("⚠️ .env file missing. Gemini AI Advisor will be disabled.")
    else:
        st.success("✅ Environment loaded.")

# Main Layout
col1, col2 = st.columns([1, 1])

with col1:
    st.header("Step 1: Upload Resume")
    uploaded_file = st.file_uploader("Upload your resume (PDF)", type="pdf")
    
    user_skills = []
    resume_text = ""
    
    if uploaded_file:
        with st.spinner("Parsing resume..."):
            # Save temporary file
            temp_path = os.path.join(ROOT_DIR, "temp_resume.pdf")
            with open(temp_path, "wb") as f:
                f.write(uploaded_file.getbuffer())
            
            resume_text = modules["parser"].extract_text(temp_path)
            user_skills = modules["parser"].extract_skills(resume_text)
            
            st.success("Resume parsed!")
            st.write("**Detected Skills:**", ", ".join(user_skills) if user_skills else "None detected.")
            
            with st.expander("Show Raw Text Preview"):
                st.text(resume_text[:1000] + "...")

with col2:
    if resume_text:
        st.header("Step 2: Recommendations")
        with st.spinner("Finding best matches..."):
            recs = modules["recommender"].recommend_jobs(resume_text)
            
            for i, rec in enumerate(recs):
                # Predict seniority level using XGBoost
                predicted_level = modules["classifier"].predict(rec['job_title'])
                
                with st.expander(f"{i+1}. {rec['job_title']} (Match: {rec['similarity_score']:.2f})"):
                    st.write(f"**Predicted Level (XGBoost):** {predicted_level}")
                    st.write(f"[View Job Posting]({rec['job_link']})")
                    if st.button(f"Analyze Gap for {rec['job_title']}", key=f"btn_{i}"):
                        st.session_state.target_job = rec['job_title']

# Bottom Section: Gap Analysis & AI Coaching
if 'target_job' in st.session_state:
    st.markdown("---")
    st.header(f"🎯 Skill Gap Analysis: {st.session_state.target_job}")
    
    with st.spinner("Analyzing skill gaps..."):
        gap = modules["analyzer"].analyze_gap(user_skills, st.session_state.target_job)
        
        if "error" in gap:
            st.error(gap["error"])
        else:
            c1, c2, c3 = st.columns(3)
            c1.metric("Match Percentage", f"{gap['match_percentage']:.1f}%")
            c2.write("**Missing Skills:**")
            c2.write(gap['missing_skills'])
            c3.write("**Matched Skills:**")
            c3.write(gap['matched_skills'])
            
            st.subheader("🤖 AI Learning Plan")
            with st.spinner("Generating personalized plan with Gemini..."):
                plan = modules["advisor"].generate_learning_plan(gap['missing_skills'], st.session_state.target_job)
                st.markdown(plan)

# Cleanup
if os.path.exists(os.path.join(ROOT_DIR, "temp_resume.pdf")):
    os.remove(os.path.join(ROOT_DIR, "temp_resume.pdf"))

# Run with: streamlit run app/streamlit_app.py