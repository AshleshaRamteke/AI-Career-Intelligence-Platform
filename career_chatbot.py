
# ==========================================
# FREE CAREER GUIDANCE CHATBOT
# ==========================================

def get_career_response(user_message, chat_history=None):

    message = user_message.lower()

    # 1. DATA ANALYST GUIDANCE

    if "data analyst" in message:

        return """
## Career Guidance: Data Analyst

A Data Analyst studies data and helps businesses make decisions.

### Skills to learn

1. Excel
2. SQL
3. Python
4. Power BI
5. Statistics
6. Data Visualization

### Beginner learning roadmap

- Days 1-5: Excel fundamentals
- Days 6-10: SQL fundamentals
- Days 11-15: Python basics
- Days 16-20: Pandas and data analysis
- Days 21-25: Power BI dashboards
- Days 26-30: Build a data analysis project

### Suggested project

Analyze sales data and create an interactive Power BI dashboard.

**Tip:** Practice SQL and Excel regularly.
"""

    # 2. DATA SCIENCE GUIDANCE

    elif "data scientist" in message or "data science" in message:

        return """
## Career Guidance: Data Scientist

A Data Scientist uses programming, statistics and machine learning
to discover patterns and make predictions.

### Skills to learn

1. Python
2. Statistics
3. SQL
4. Pandas and NumPy
5. Machine Learning
6. Scikit-learn

### Learning roadmap

- Week 1: Python and statistics
- Week 2: Pandas and NumPy
- Week 3: Data visualization
- Week 4: Machine learning basics

### Suggested project

Build a student performance prediction model.

**Tip:** Strengthen mathematics and Python fundamentals first.
"""

    # 3. AI AND MACHINE LEARNING GUIDANCE

    elif "artificial intelligence" in message or "machine learning" in message or "ai career" in message:

        return """
## Career Guidance: AI and Machine Learning

AI professionals develop applications that can learn from data
and perform intelligent tasks.

### Skills to learn

1. Python
2. Mathematics
3. Statistics
4. Machine Learning
5. Deep Learning
6. TensorFlow or PyTorch

### Suggested learning order

- Python programming
- Mathematics and statistics
- Machine learning algorithms
- Neural networks
- Deep learning projects

### Suggested project

Build a machine learning model that predicts house prices.

**Tip:** Start with basic machine learning before deep learning.
"""

    # 4. INTERVIEW PREPARATION

    elif "interview" in message:

        return """
## Interview Preparation Guide

Prepare these topics before attending a fresher interview.

### HR questions

1. Tell me about yourself.
2. What are your strengths?
3. Why should we hire you?
4. What are your career goals?
5. Why do you want this role?

### Technical preparation

- Python fundamentals
- SQL queries
- Basic statistics
- Data analysis concepts
- Your academic projects

### Practice task

Prepare a two-minute professional introduction.

**Tip:** Practice speaking your answers aloud every day.
"""

    # 5. RESUME GUIDANCE

    elif "resume" in message or "cv" in message:

        return """
## Resume Improvement Guide

A fresher resume should clearly explain your education,
technical skills and practical experience.

### Recommended sections

1. Professional Summary
2. Education
3. Technical Skills
4. Internships
5. Academic Projects
6. Certifications

### Important tips

- Use clear and simple language.
- Highlight relevant technical skills.
- Explain your project contributions.
- Avoid false experience or achievements.
- Keep formatting professional.

**Tip:** Customize your resume for each job description.
"""

    # 6. SKILL DEVELOPMENT

    elif "skill" in message or "learn" in message:

        return """
## Technical Skill Development

If you are starting from the beginning, follow this order:

1. Python fundamentals
2. SQL and databases
3. Excel
4. Statistics
5. Pandas and NumPy
6. Power BI
7. Practical projects

### Daily practice

- 1 hour: Learn concepts
- 1 hour: Practice coding
- 30 minutes: Solve exercises
- 30 minutes: Review what you learned

**Tip:** Build small projects instead of only watching tutorials.
"""

    # 7. CAREER CHOICE

    elif "career" in message or "job" in message:

        return """
## Career Options for Freshers

Here are some career paths you can explore:

1. Data Analyst
2. Business Intelligence Analyst
3. Data Scientist
4. Python Developer
5. Data Engineer
6. Machine Learning Engineer

### How to choose?

Consider:

- Your interests
- Your existing skills
- Your preferred work
- Your learning goals
- Available job opportunities

**Tip:** Explore different roles before making a final decision.
"""

    # 8. GREETING

    elif any(word in message for word in ["hello", "hi", "hey"]):

        return """
Hello! 👋 Welcome to the AI Career Guidance Assistant.

I can help you with:

- Career selection
- Technical skills
- Data Analyst learning roadmaps
- Interview preparation
- Resume improvement

What would you like to explore today?
"""

    # 9. DEFAULT RESPONSE

    else:

        return """
## Career Guidance Assistant

Thank you for your question!

I can currently help with these topics:

1. Data Analyst career
2. Data Scientist career
3. AI and Machine Learning
4. Technical interview preparation
5. Resume improvement
6. Technical skill development

Try asking a question about one of these topics.

For example:

"How can I become a Data Analyst?"
"""
