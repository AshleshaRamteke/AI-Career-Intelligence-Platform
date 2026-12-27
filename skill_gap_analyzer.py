
# ==========================================
# PERSONALIZED SKILL GAP ANALYZER
# ==========================================

# 1. JOB SKILL REQUIREMENTS

JOB_SKILLS = {

    "Data Analyst": {
        "skills": {
            "Python": "High",
            "SQL": "High",
            "Excel": "High",
            "Power BI": "High",
            "Statistics": "High",
            "Pandas": "Medium",
            "Tableau": "Medium",
            "NumPy": "Medium"
        }
    },

    "Data Scientist": {
        "skills": {
            "Python": "High",
            "Statistics": "High",
            "Machine Learning": "High",
            "SQL": "Medium",
            "Pandas": "High",
            "NumPy": "High",
            "Scikit-Learn": "High",
            "Deep Learning": "Medium"
        }
    },

    "Machine Learning Engineer": {
        "skills": {
            "Python": "High",
            "Machine Learning": "High",
            "Deep Learning": "High",
            "TensorFlow": "High",
            "PyTorch": "High",
            "Scikit-Learn": "High",
            "SQL": "Medium"
        }
    },

    "Business Intelligence Analyst": {
        "skills": {
            "SQL": "High",
            "Excel": "High",
            "Power BI": "High",
            "Tableau": "Medium",
            "Statistics": "Medium",
            "Data Analysis": "High"
        }
    },

    "AI Engineer": {
        "skills": {
            "Python": "High",
            "Artificial Intelligence": "High",
            "Machine Learning": "High",
            "Deep Learning": "High",
            "NLP": "Medium",
            "TensorFlow": "Medium",
            "PyTorch": "Medium"
        }
    },

    "Data Engineer": {
        "skills": {
            "Python": "High",
            "SQL": "High",
            "MySQL": "High",
            "AWS": "Medium",
            "Data Engineering": "High",
            "Cloud Computing": "Medium"
        }
    }
}


# 2. SKILL IMPORTANCE POINTS

PRIORITY_POINTS = {
    "High": 3,
    "Medium": 2,
    "Low": 1
}


# 3. NORMALIZE SKILLS

def normalize_skills(skills):

    return {
        skill.strip().lower()
        for skill in skills
        if skill.strip()
    }


# 4. ANALYZE SKILL GAPS

def analyze_skill_gaps(user_skills, target_job):

    if target_job not in JOB_SKILLS:
        return None

    user_skill_set = normalize_skills(user_skills)

    required_skills = JOB_SKILLS[target_job]["skills"]

    matched_skills = []
    missing_skills = []

    total_points = 0
    earned_points = 0

    for skill, importance in required_skills.items():

        points = PRIORITY_POINTS[importance]

        total_points += points

        if skill.lower() in user_skill_set:

            matched_skills.append({
                "skill": skill,
                "importance": importance
            })

            earned_points += points

        else:

            missing_skills.append({
                "skill": skill,
                "importance": importance,
                "priority_points": points
            })

    readiness_score = round(
        (earned_points / total_points) * 100,
        2
    )

    missing_skills.sort(
        key=lambda item: item["priority_points"],
        reverse=True
    )

    return {
        "target_job": target_job,
        "matched_skills": matched_skills,
        "missing_skills": missing_skills,
        "readiness_score": readiness_score,
        "total_required_skills": len(required_skills),
        "matched_count": len(matched_skills),
        "missing_count": len(missing_skills)
    }


# 5. GENERATE 30-DAY LEARNING ROADMAP

def generate_learning_roadmap(missing_skills):

    if not missing_skills:
        return []

    roadmap = []

    total_skills = len(missing_skills)

    for index, item in enumerate(missing_skills):

        start_day = (
            index * 30 // total_skills
        ) + 1

        end_day = (
            (index + 1) * 30 // total_skills
        )

        roadmap.append({

            "skill": item["skill"],

            "importance": item["importance"],

            "start_day": start_day,

            "end_day": end_day

        })

    return roadmap


# 6. COMPLETE SKILL GAP REPORT

def generate_skill_gap_report(user_skills, target_job):

    analysis = analyze_skill_gaps(
        user_skills,
        target_job
    )

    if analysis is None:
        return None

    roadmap = generate_learning_roadmap(
        analysis["missing_skills"]
    )

    analysis["learning_roadmap"] = roadmap

    return analysis
