
import streamlit as st
import pandas as pd

from pathlib import Path

from resume_analyzer import (
    extract_resume_text,
    extract_skills,
    suggest_roles,
    analyze_job_match
)

from career_recommender import recommend_careers
from skill_gap_analyzer import generate_skill_gap_report

from job_recommender import (
    recommend_jobs,
    get_job_roles,
    get_job_locations
)

from career_chatbot import get_career_response


# ==========================================
# PAGE CONFIGURATION
# ==========================================

st.set_page_config(
    page_title="AI Career Intelligence Platform",
    page_icon="💼",
    layout="wide"
)


# ==========================================
# FUTURISTIC GRADIENT THEME
# ==========================================

css_path = Path(__file__).parent / "style.css"

if css_path.exists():
    custom_css = css_path.read_text(encoding="utf-8")
    st.markdown(
        f"<style>{custom_css}</style>",
        unsafe_allow_html=True
    )
else:
    st.warning("style.css not found. Default theme is active.")


# ==========================================
# MAIN TITLE
# ==========================================

st.markdown("""
<div style="
    padding: 25px;
    border-radius: 18px;
    background: linear-gradient(120deg, #5222a8, #2449a8, #111b43);
    border: 1px solid rgba(180,150,255,0.4);
    margin-bottom: 25px;
">
    <h1 style="color:white; margin-bottom:8px;">
        💼 AI Career Intelligence Platform
    </h1>
    <p style="color:#e0d7ff; font-size:16px; margin:0;">
        Explore salaries, analyze resumes, discover careers,
        identify skill gaps and receive career guidance.
    </p>
</div>
""", unsafe_allow_html=True)


# ==========================================
# SIDEBAR NAVIGATION
# ==========================================

st.sidebar.markdown("""
<div style="
    padding:15px;
    border-radius:15px;
    background:linear-gradient(135deg,#7137bd,#2851a8);
    margin-bottom:20px;
">
    <h2 style="color:white; text-align:center; margin:0;">
        ✨ CAREER AI
    </h2>
    <p style="color:#e9ddff; text-align:center; margin:5px 0 0;">
        Your Career Companion
    </p>
</div>
""", unsafe_allow_html=True)

st.sidebar.title("Navigation")

page = st.sidebar.radio(
    "Choose a Module",
    [
        "Salary Dashboard",
        "AI Resume Analyzer",
        "AI Career Recommendation",
        "Skill Gap Analysis",
        "Job Recommendation",
        "AI Career Guidance Chatbot"
    ]
)

st.sidebar.divider()

st.sidebar.caption("🚀 AI Career Intelligence Platform")
st.sidebar.caption("Explore. Analyze. Grow.")


# ==========================================
# MODULE 1: SALARY DASHBOARD
# ==========================================

if page == "Salary Dashboard":

    st.header("📊 Employee Salary Dashboard")

    try:

        base_path = Path(__file__).parent / "data" / "processed"

        salary_by_job = pd.read_csv(
            base_path / "salary_by_designation.csv"
        )

        salary_by_city = pd.read_csv(
            base_path / "salary_by_city.csv"
        )

        st.success("Aggregated salary data loaded successfully!")

        designations = sorted(
            salary_by_job["Designation"].dropna().unique()
        )

        selected_designation = st.sidebar.selectbox(
            "Select Job Designation",
            ["All"] + list(designations)
        )

        if selected_designation != "All":

            filtered_jobs = salary_by_job[
                salary_by_job["Designation"] == selected_designation
            ]

        else:

            filtered_jobs = salary_by_job.copy()

        total_employees = int(
            filtered_jobs["Employee_Count"].sum()
        )

        average_salary = (
            (
                filtered_jobs["Average_Salary"]
                * filtered_jobs["Employee_Count"]
            ).sum() / total_employees
            if total_employees > 0 else 0
        )

        highest_group_average = (
            filtered_jobs["Average_Salary"].max()
            if total_employees > 0 else 0
        )

        col1, col2, col3 = st.columns(3)

        col1.metric(
            "Employees Represented",
            f"{total_employees:,}"
        )

        col2.metric(
            "Average Salary",
            f"₹{average_salary:,.0f}"
        )

        col3.metric(
            "Highest Group Average",
            f"₹{highest_group_average:,.0f}"
        )

        st.divider()

        st.subheader("Average Salary by Designation")

        job_chart = (
            filtered_jobs.set_index("Designation")["Average_Salary"]
            .sort_values(ascending=False)
        )

        st.bar_chart(job_chart.head(10))

        st.subheader("Average Salary by City")

        city_chart = (
            salary_by_city.set_index("JobCity")["Average_Salary"]
            .sort_values(ascending=False)
        )

        st.bar_chart(city_chart.head(10))

        st.caption(
            "Salary figures are historical aggregated dataset observations, "
            "not current market salary estimates."
        )

        st.info(
            "Individual employee records are not displayed."
        )

    except FileNotFoundError:

        st.error(
            "Salary summary files were not found. "
            "Please check the data/processed folder."
        )

    except Exception as error:

        st.error(f"Could not load salary dashboard: {error}")


# ==========================================
# MODULE 2: AI RESUME ANALYZER
# ==========================================

elif page == "AI Resume Analyzer":

    st.header("📄 AI Resume Analyzer")

    st.write(
        "Upload your resume to identify skills and explore "
        "suitable career opportunities."
    )

    uploaded_resume = st.file_uploader(
        "Upload Your Resume",
        type=["pdf", "docx"]
    )

    if uploaded_resume is not None:

        resume_text = extract_resume_text(uploaded_resume)

        if resume_text.startswith("Error reading resume"):

            st.error(resume_text)

        elif not resume_text.strip():

            st.warning(
                "No readable text found. Please upload another resume."
            )

        else:

            st.success("Resume uploaded successfully!")

            found_skills = extract_skills(resume_text)

            st.subheader("Skills Identified")

            if found_skills:
                st.write(", ".join(found_skills))
            else:
                st.info("No matching skills were detected.")

            st.divider()

            st.subheader("Suitable Career Recommendations")

            recommendations = suggest_roles(found_skills)

            for item in recommendations:

                st.write(
                    f"**{item['role']}** - {item['score']}% skill coverage"
                )

                st.progress(int(item["score"]))

            st.divider()

            st.subheader("Job Description Matching")

            job_description = st.text_area(
                "Paste the Job Description",
                height=180
            )

            if st.button("Analyze Resume Match"):

                if not job_description.strip():

                    st.warning("Please enter a job description.")

                else:

                    result = analyze_job_match(
                        resume_text,
                        job_description
                    )

                    st.metric(
                        "Text Similarity Score",
                        f"{result['match_score']}%"
                    )

                    st.write("**Matching Skills:**")

                    st.write(
                        ", ".join(result["matched_skills"])
                        if result["matched_skills"]
                        else "No matching skills found."
                    )

                    st.write("**Missing Skills:**")

                    st.write(
                        ", ".join(result["missing_skills"])
                        if result["missing_skills"]
                        else "No missing skills detected."
                    )

                    st.info(
                        "This uses text similarity and keyword-based "
                        "skill matching. It does not guarantee job selection."
                    )


# ==========================================
# MODULE 3: AI CAREER RECOMMENDATION
# ==========================================

elif page == "AI Career Recommendation":

    st.header("🎯 AI Career Recommendation System")

    st.write(
        "Enter your existing skills to discover suitable career paths."
    )

    skills_input = st.text_area(
        "Enter Your Skills (comma-separated)",
        placeholder="Python, SQL, Excel, Power BI, Tableau",
        height=120
    )

    if st.button("Recommend My Career"):

        if not skills_input.strip():

            st.warning("Please enter your skills.")

        else:

            user_skills = [
                skill.strip()
                for skill in skills_input.split(",")
                if skill.strip()
            ]

            recommendations = recommend_careers(user_skills)

            st.subheader("Your Career Recommendations")

            for item in recommendations:

                st.write(f"### {item['career']}")

                st.metric(
                    "Skill Readiness",
                    f"{item['readiness']}%"
                )

                st.progress(int(item["readiness"]))

                st.write("**Skills You Have:**")

                st.write(
                    ", ".join(item["matched_skills"])
                    if item["matched_skills"]
                    else "No matching skills yet."
                )

                st.write("**Skills to Improve:**")

                st.write(
                    ", ".join(item["missing_skills"])
                    if item["missing_skills"]
                    else "No missing skills."
                )

                st.write("**Suggested Learning Topics:**")

                for topic in item["learning_roadmap"]:
                    st.write(f"- {topic}")

                st.divider()


# ==========================================
# MODULE 4: SKILL GAP ANALYSIS
# ==========================================

elif page == "Skill Gap Analysis":

    st.header("📊 Personalized Skill Gap Analysis")

    st.write(
        "Compare your existing skills with your target career."
    )

    skills_input = st.text_area(
        "Enter your current skills (comma-separated)",
        placeholder="Python, SQL, Excel, Power BI",
        height=120
    )

    target_job = st.selectbox(
        "Select Your Target Career",
        [
            "Data Analyst",
            "Data Scientist",
            "Machine Learning Engineer",
            "Business Intelligence Analyst",
            "AI Engineer",
            "Data Engineer"
        ]
    )

    if st.button("Analyze My Skill Gaps"):

        if not skills_input.strip():

            st.warning("Please enter your current skills.")

        else:

            user_skills = [
                skill.strip()
                for skill in skills_input.split(",")
                if skill.strip()
            ]

            report = generate_skill_gap_report(
                user_skills,
                target_job
            )

            if report:

                st.subheader("Your Career Readiness")

                st.metric(
                    "Weighted Skill Coverage",
                    f"{report['readiness_score']}%"
                )

                st.progress(int(report["readiness_score"]))

                col1, col2 = st.columns(2)

                col1.metric("Matched Skills", report["matched_count"])

                col2.metric("Missing Skills", report["missing_count"])

                st.divider()

                st.subheader("Skills You Already Have")

                if report["matched_skills"]:

                    for item in report["matched_skills"]:

                        st.write(
                            f"✅ {item['skill']} "
                            f"({item['importance']} priority)"
                        )

                else:

                    st.info("No required skills matched yet.")

                st.divider()

                st.subheader("Skills You Need to Learn")

                if report["missing_skills"]:

                    for item in report["missing_skills"]:

                        st.write(
                            f"📌 {item['skill']} "
                            f"({item['importance']} priority)"
                        )

                else:

                    st.success("You have all the listed skills!")

                st.divider()

                st.subheader("Your 30-Day Learning Roadmap")

                if report["learning_roadmap"]:

                    for item in report["learning_roadmap"]:

                        st.write(
                            f"**Days {item['start_day']}-"
                            f"{item['end_day']}: {item['skill']}**"
                        )

                        st.caption(f"Priority: {item['importance']}")

                else:

                    st.success(
                        "Focus on practical projects and experience!"
                    )

                st.info(
                    "This is a rule-based skill coverage estimate, "
                    "not a guarantee of employment."
                )


# ==========================================
# MODULE 5: JOB RECOMMENDATION
# ==========================================

elif page == "Job Recommendation":

    st.header("💼 Job Recommendation System")

    st.write(
        "Find suitable sample job opportunities based on your skills."
    )

    skills_input = st.text_area(
        "Your Skills (comma-separated)",
        placeholder="Python, SQL, Excel, Power BI, Tableau",
        height=120
    )

    col1, col2 = st.columns(2)

    with col1:

        selected_role = st.selectbox(
            "Preferred Job Role",
            ["All"] + get_job_roles()
        )

    with col2:

        selected_location = st.selectbox(
            "Preferred Location",
            ["All"] + get_job_locations()
        )

    if st.button("Find Suitable Jobs"):

        if not skills_input.strip():

            st.warning("Please enter your skills.")

        else:

            candidate_skills = [
                skill.strip()
                for skill in skills_input.split(",")
                if skill.strip()
            ]

            job_results = recommend_jobs(
                candidate_skills,
                selected_role,
                selected_location
            )

            st.divider()

            st.subheader("Recommended Jobs")

            if job_results:

                st.success(
                    f"{len(job_results)} matching sample listings found."
                )

                for job in job_results:

                    st.write(f"### {job['title']}")

                    st.write(f"**Company:** {job['company']}")

                    st.write(f"**Location:** {job['location']}")

                    st.write(f"**Experience:** {job['experience']}")

                    st.write(f"**Description:** {job['description']}")

                    st.metric(
                        "Skill Match",
                        f"{job['match_score']}%"
                    )

                    st.progress(int(job["match_score"]))

                    st.write("**Matched Skills:**")

                    st.write(
                        ", ".join(job["matched_skills"])
                        if job["matched_skills"]
                        else "No matching skills yet."
                    )

                    st.write("**Skills to Learn:**")

                    st.write(
                        ", ".join(job["missing_skills"])
                        if job["missing_skills"]
                        else "No missing skills."
                    )

                    st.divider()

            else:

                st.warning(
                    "No jobs found. Try changing your preferences."
                )

    st.caption(
        "These are demonstration listings, not verified live vacancies."
    )


# ==========================================
# MODULE 6: CAREER GUIDANCE CHATBOT
# ==========================================

elif page == "AI Career Guidance Chatbot":

    st.header("🤖 AI Career Guidance Chatbot")

    st.write(
        "Ask questions about career choices, technical skills, "
        "interviews, resumes and learning roadmaps."
    )

    if "career_chat_history" not in st.session_state:

        st.session_state.career_chat_history = []

    if st.button("Clear Conversation"):

        st.session_state.career_chat_history = []

        st.rerun()

    for message in st.session_state.career_chat_history:

        with st.chat_message(message["role"]):

            st.markdown(message["content"])

    user_message = st.chat_input(
        "Ask your career-related question..."
    )

    if user_message:

        with st.chat_message("user"):

            st.markdown(user_message)

        with st.chat_message("assistant"):

            with st.spinner("Thinking..."):

                response = get_career_response(
                    user_message,
                    st.session_state.career_chat_history
                )

                st.markdown(response)

        st.session_state.career_chat_history.append({
            "role": "user",
            "content": user_message
        })

        st.session_state.career_chat_history.append({
            "role": "assistant",
            "content": response
        })


# ==========================================
# FOOTER
# ==========================================

st.divider()

st.markdown("""
<div style="
    text-align:center;
    padding:18px;
    border-radius:12px;
    background:linear-gradient(90deg,#30145c,#173d83,#30145c);
">
    <p style="color:white; margin:0;">
        💜 AI Career Intelligence Platform
    </p>
    <p style="color:#d8ccff; font-size:12px; margin:5px 0 0;">
        Explore • Analyze • Learn • Grow
    </p>
</div>
""", unsafe_allow_html=True)
