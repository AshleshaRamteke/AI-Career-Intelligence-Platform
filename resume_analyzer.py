
import re
import pdfplumber
from docx import Document
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.metrics.pairwise import cosine_similarity


# --------------------------------
# 1. EXTRACT TEXT FROM RESUME
# --------------------------------

def extract_resume_text(uploaded_file):

    file_name = uploaded_file.name.lower()

    try:
        if file_name.endswith(".pdf"):

            text = ""

            with pdfplumber.open(uploaded_file) as pdf:
                for page in pdf.pages:
                    page_text = page.extract_text()

                    if page_text:
                        text += page_text + "\n"

            return text

        elif file_name.endswith(".docx"):

            document = Document(uploaded_file)

            text = "\n".join(
                paragraph.text
                for paragraph in document.paragraphs
            )

            return text

        else:
            return "Unsupported file format. Upload PDF or DOCX."

    except Exception as error:
        return f"Error reading resume: {error}"


# --------------------------------
# 2. DETECT SKILLS IN RESUME
# --------------------------------

SKILLS = [
    "python",
    "java",
    "sql",
    "mysql",
    "excel",
    "power bi",
    "tableau",
    "machine learning",
    "deep learning",
    "artificial intelligence",
    "data analysis",
    "data science",
    "statistics",
    "pandas",
    "numpy",
    "matplotlib",
    "scikit-learn",
    "tensorflow",
    "pytorch",
    "nlp",
    "natural language processing",
    "computer vision",
    "aws",
    "azure",
    "cloud computing",
    "data engineering",
    "html",
    "css",
    "javascript",
    "react",
    "git",
    "linux",
    "communication",
    "leadership",
    "problem solving",
    "project management"
]


def extract_skills(resume_text):

    text = resume_text.lower()

    found_skills = []

    for skill in SKILLS:

        pattern = r"(?<!\w)" + re.escape(skill) + r"(?!\w)"

        if re.search(pattern, text):
            found_skills.append(skill.title())

    return sorted(found_skills)


# --------------------------------
# 3. SUGGEST SUITABLE CAREER ROLES
# --------------------------------

CAREER_ROLES = {

    "Data Analyst": [
        "Python",
        "Sql",
        "Excel",
        "Power Bi",
        "Tableau",
        "Statistics",
        "Data Analysis"
    ],

    "Data Scientist": [
        "Python",
        "Sql",
        "Machine Learning",
        "Statistics",
        "Pandas",
        "Numpy",
        "Scikit-Learn"
    ],

    "Machine Learning Engineer": [
        "Python",
        "Machine Learning",
        "Deep Learning",
        "Tensorflow",
        "Pytorch",
        "Scikit-Learn"
    ],

    "Business Intelligence Analyst": [
        "Sql",
        "Excel",
        "Power Bi",
        "Tableau",
        "Data Analysis"
    ],

    "AI Engineer": [
        "Python",
        "Artificial Intelligence",
        "Machine Learning",
        "Deep Learning",
        "Nlp",
        "Tensorflow"
    ],

    "Data Engineer": [
        "Python",
        "Sql",
        "Mysql",
        "Aws",
        "Data Engineering",
        "Cloud Computing"
    ]
}


def suggest_roles(found_skills):

    found = {skill.lower() for skill in found_skills}

    role_scores = []

    for role, required_skills in CAREER_ROLES.items():

        matched = [
            skill for skill in required_skills
            if skill.lower() in found
        ]

        score = (
            len(matched) / len(required_skills)
        ) * 100

        role_scores.append({
            "role": role,
            "score": round(score, 2),
            "matched_skills": matched
        })

    return sorted(
        role_scores,
        key=lambda item: item["score"],
        reverse=True
    )


# --------------------------------
# 4. COMPARE RESUME WITH JOB DESCRIPTION
# --------------------------------

def analyze_job_match(resume_text, job_description):

    if not resume_text.strip():
        return {
            "match_score": 0,
            "matched_skills": [],
            "missing_skills": []
        }

    if not job_description.strip():
        return {
            "match_score": 0,
            "matched_skills": [],
            "missing_skills": []
        }

    vectorizer = TfidfVectorizer(stop_words="english")

    try:
        vectors = vectorizer.fit_transform([
            resume_text,
            job_description
        ])

        similarity = cosine_similarity(
            vectors[0:1],
            vectors[1:2]
        )[0][0]

        match_score = round(similarity * 100, 2)

    except ValueError:
        match_score = 0

    resume_skills = extract_skills(resume_text)

    job_skills = extract_skills(job_description)

    resume_skill_set = {
        skill.lower() for skill in resume_skills
    }

    matched_skills = [
        skill for skill in job_skills
        if skill.lower() in resume_skill_set
    ]

    missing_skills = [
        skill for skill in job_skills
        if skill.lower() not in resume_skill_set
    ]

    return {
        "match_score": match_score,
        "matched_skills": matched_skills,
        "missing_skills": missing_skills
    }
