
# ==========================================
# AI CAREER RECOMMENDATION SYSTEM
# ==========================================

# 1. CAREER DATABASE

CAREER_DATABASE = {

    "Data Analyst": {
        "skills": [
            "Python", "Sql", "Excel",
            "Power Bi", "Tableau",
            "Statistics", "Pandas"
        ],
        "learning": [
            "Advanced SQL queries",
            "Excel data analysis",
            "Power BI dashboards",
            "Python Pandas",
            "Statistics and data visualization"
        ]
    },

    "Data Scientist": {
        "skills": [
            "Python", "Sql", "Statistics",
            "Machine Learning", "Pandas",
            "Numpy", "Scikit-Learn"
        ],
        "learning": [
            "Python for data science",
            "Statistics and probability",
            "Machine learning algorithms",
            "Pandas and NumPy",
            "Scikit-learn projects"
        ]
    },

    "Machine Learning Engineer": {
        "skills": [
            "Python", "Machine Learning",
            "Deep Learning", "Tensorflow",
            "Pytorch", "Scikit-Learn"
        ],
        "learning": [
            "Machine learning algorithms",
            "Deep learning fundamentals",
            "Neural networks",
            "TensorFlow or PyTorch",
            "Model deployment"
        ]
    },

    "Business Intelligence Analyst": {
        "skills": [
            "Sql", "Excel", "Power Bi",
            "Tableau", "Data Analysis",
            "Statistics"
        ],
        "learning": [
            "Advanced SQL",
            "Power BI and DAX",
            "Dashboard design",
            "Business reporting",
            "Data storytelling"
        ]
    },

    "AI Engineer": {
        "skills": [
            "Python", "Artificial Intelligence",
            "Machine Learning", "Deep Learning",
            "Nlp", "Tensorflow"
        ],
        "learning": [
            "Python programming",
            "Machine learning",
            "Deep learning",
            "Natural language processing",
            "AI application development"
        ]
    },

    "Data Engineer": {
        "skills": [
            "Python", "Sql", "Mysql",
            "Aws", "Data Engineering",
            "Cloud Computing"
        ],
        "learning": [
            "Advanced SQL",
            "Python programming",
            "ETL pipelines",
            "AWS data services",
            "Data warehousing"
        ]
    }
}


# 2. NORMALIZE SKILLS

def normalize_skills(skills):

    return {
        skill.strip().lower()
        for skill in skills
        if skill.strip()
    }


# 3. RECOMMEND CAREERS

def recommend_careers(user_skills):

    user_skill_set = normalize_skills(user_skills)

    recommendations = []

    for career, details in CAREER_DATABASE.items():

        required_skills = details["skills"]

        matched_skills = [
            skill for skill in required_skills
            if skill.lower() in user_skill_set
        ]

        missing_skills = [
            skill for skill in required_skills
            if skill.lower() not in user_skill_set
        ]

        readiness = round(
            len(matched_skills) / len(required_skills) * 100,
            2
        )

        recommendations.append({

            "career": career,

            "readiness": readiness,

            "matched_skills": matched_skills,

            "missing_skills": missing_skills,

            "learning_roadmap": details["learning"]

        })

    return sorted(
        recommendations,
        key=lambda item: item["readiness"],
        reverse=True
    )


# 4. GET TOP CAREER RECOMMENDATIONS

def get_top_careers(user_skills, limit=3):

    recommendations = recommend_careers(user_skills)

    return recommendations[:limit]


# 5. GENERATE SKILL DEVELOPMENT PLAN

def generate_skill_plan(user_skills, career):

    user_skill_set = normalize_skills(user_skills)

    if career not in CAREER_DATABASE:
        return None

    required_skills = CAREER_DATABASE[career]["skills"]

    missing_skills = [
        skill for skill in required_skills
        if skill.lower() not in user_skill_set
    ]

    return {
        "career": career,
        "missing_skills": missing_skills,
        "learning_roadmap": CAREER_DATABASE[career]["learning"]
    }
