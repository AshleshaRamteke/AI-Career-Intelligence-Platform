
# ==========================================
# MODULE 5: JOB RECOMMENDATION SYSTEM
# ==========================================

# These are sample job listings for development.
# They are not live vacancies.

JOB_DATABASE = [

    {
        "job_id": 1,
        "title": "Data Analyst",
        "company": "Demo Employer",
        "location": "Pune",
        "experience": "Fresher",
        "skills": [
            "Python", "SQL", "Excel",
            "Power BI", "Statistics"
        ],
        "description": "Analyze datasets and create business reports."
    },

    {
        "job_id": 2,
        "title": "Junior Data Scientist",
        "company": "Demo Employer",
        "location": "Mumbai",
        "experience": "Fresher",
        "skills": [
            "Python", "SQL", "Machine Learning",
            "Pandas", "NumPy", "Statistics"
        ],
        "description": "Work with data and build predictive models."
    },

    {
        "job_id": 3,
        "title": "Business Intelligence Analyst",
        "company": "Demo Employer",
        "location": "Pune",
        "experience": "Fresher",
        "skills": [
            "SQL", "Excel", "Power BI",
            "Tableau", "Data Analysis"
        ],
        "description": "Build dashboards and business intelligence reports."
    },

    {
        "job_id": 4,
        "title": "Python Developer",
        "company": "Demo Employer",
        "location": "Nagpur",
        "experience": "Fresher",
        "skills": [
            "Python", "SQL", "Java",
            "Git", "Problem Solving"
        ],
        "description": "Develop and maintain Python applications."
    },

    {
        "job_id": 5,
        "title": "Machine Learning Intern",
        "company": "Demo Employer",
        "location": "Bangalore",
        "experience": "Fresher",
        "skills": [
            "Python", "Machine Learning",
            "Scikit-Learn", "Pandas", "NumPy"
        ],
        "description": "Assist with machine learning experiments and projects."
    },

    {
        "job_id": 6,
        "title": "Data Engineer",
        "company": "Demo Employer",
        "location": "Hyderabad",
        "experience": "Fresher",
        "skills": [
            "Python", "SQL", "MySQL",
            "AWS", "Data Engineering"
        ],
        "description": "Work with data pipelines and databases."
    },

    {
        "job_id": 7,
        "title": "Power BI Developer",
        "company": "Demo Employer",
        "location": "Pune",
        "experience": "Fresher",
        "skills": [
            "Power BI", "SQL", "Excel",
            "Data Analysis", "Statistics"
        ],
        "description": "Create interactive dashboards and reports."
    },

    {
        "job_id": 8,
        "title": "AI Developer Intern",
        "company": "Demo Employer",
        "location": "Remote",
        "experience": "Fresher",
        "skills": [
            "Python", "Artificial Intelligence",
            "Machine Learning", "Deep Learning"
        ],
        "description": "Assist in developing AI-powered applications."
    }
]


# ==========================================
# 1. NORMALIZE SKILL NAMES
# ==========================================

SKILL_ALIASES = {
    "powerbi": "power bi",
    "scikit learn": "scikit-learn",
    "ml": "machine learning",
    "ai": "artificial intelligence",
    "natural language processing": "nlp"
}


def normalize_skill(skill):

    normalized = skill.strip().lower()

    return SKILL_ALIASES.get(
        normalized,
        normalized
    )


# ==========================================
# 2. RECOMMEND SUITABLE JOBS
# ==========================================

def recommend_jobs(
    candidate_skills,
    preferred_role="All",
    preferred_location="All"
):

    user_skills = {
        normalize_skill(skill)
        for skill in candidate_skills
        if skill.strip()
    }

    recommendations = []

    for job in JOB_DATABASE:

        # Apply role filter

        if (
            preferred_role != "All"
            and preferred_role.lower() not in job["title"].lower()
        ):
            continue

        # Apply location filter

        if (
            preferred_location != "All"
            and preferred_location.lower() != job["location"].lower()
        ):
            continue

        required_skills = job["skills"]

        matched_skills = [
            skill for skill in required_skills
            if normalize_skill(skill) in user_skills
        ]

        missing_skills = [
            skill for skill in required_skills
            if normalize_skill(skill) not in user_skills
        ]

        match_score = round(
            len(matched_skills) / len(required_skills) * 100,
            2
        )

        recommendations.append({

            "job_id": job["job_id"],
            "title": job["title"],
            "company": job["company"],
            "location": job["location"],
            "experience": job["experience"],
            "description": job["description"],
            "required_skills": required_skills,
            "matched_skills": matched_skills,
            "missing_skills": missing_skills,
            "match_score": match_score

        })

    return sorted(
        recommendations,
        key=lambda item: item["match_score"],
        reverse=True
    )


# ==========================================
# 3. GET TOP JOB RECOMMENDATIONS
# ==========================================

def get_top_jobs(
    candidate_skills,
    preferred_role="All",
    preferred_location="All",
    limit=5
):

    jobs = recommend_jobs(
        candidate_skills,
        preferred_role,
        preferred_location
    )

    return jobs[:limit]


# ==========================================
# 4. GET AVAILABLE JOB ROLES
# ==========================================

def get_job_roles():

    return sorted({
        job["title"]
        for job in JOB_DATABASE
    })


# ==========================================
# 5. GET AVAILABLE LOCATIONS
# ==========================================

def get_job_locations():

    return sorted({
        job["location"]
        for job in JOB_DATABASE
    })
