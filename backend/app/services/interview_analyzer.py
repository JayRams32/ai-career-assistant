
from backend.app.services.job_analyzer import extract_job_requirements


QUESTION_BANK = {
    "Python": "Explain the difference between a list, tuple and dictionary in Python.",
    "Java": "Explain the principles of object-oriented programming in Java.",
    "JavaScript": "What is the difference between var, let and const?",
    "SQL": "Explain the difference between INNER JOIN and LEFT JOIN.",
    "FastAPI": "How would you build and validate a REST endpoint using FastAPI?",
    "Django": "Explain how Django's model-view-template architecture works.",
    "Flask": "How does routing work in Flask?",
    "Spring Boot": "How does dependency injection work in Spring Boot?",
    "React": "Explain the purpose of components, props and state in React.",
    "Node.js": "What is the event loop in Node.js?",
    "PostgreSQL": "How would you design a relational database for a new application?",
    "MySQL": "What are primary keys and foreign keys?",
    "MongoDB": "When would you choose MongoDB over a relational database?",
    "Git": "Explain the difference between git merge and git rebase.",
    "GitHub": "How would you use GitHub to collaborate with a development team?",
    "Docker": "What problem does Docker solve in software development?",
    "AWS": "Which AWS services would you consider when deploying a web application?",
    "Azure": "Describe how you would deploy an application using Microsoft Azure.",
    "HTML": "What is the purpose of semantic HTML?",
    "CSS": "Explain the CSS box model.",
    "REST API": "What are the main principles of REST API design?",
    "API Development": "How would you design an API that other developers can use?",
    "Database Management": "How would you maintain data integrity in a database?",
    "Machine Learning": "Explain the difference between supervised and unsupervised learning.",
    "Data Analysis": "How would you approach analysing an unfamiliar dataset?",
    "Power BI": "How would you create a useful business dashboard in Power BI?",
    "Excel": "Which Excel functions would you use to analyse a large dataset?",
    "C++": "Explain the difference between a pointer and a reference in C++.",
    "C#": "Explain the purpose of classes and interfaces in C#.",
    "PHP": "How does PHP interact with a database?"
}


def generate_interview_questions(
    resume_skills: list,
    job_description: str,
    resume_text: str = ""
) -> dict:

    requirements = extract_job_requirements(job_description)

    required = requirements["required_skills"]
    preferred = requirements["preferred_skills"]

    resume_set = {skill.lower() for skill in resume_skills}

    questions = []

    # Technical questions based on required skills.
    for skill in required:
        if skill in QUESTION_BANK:
            questions.append({
                "category": "Technical",
                "skill": skill,
                "question": QUESTION_BANK[skill],
                "focus": "Essential job requirement",
                "answer_tip": (
                    f"Explain your understanding of {skill}, "
                    "give a practical example and describe how you would "
                    "use it in a real project."
                )
            })

    # Questions based on preferred skills.
    for skill in preferred:
        if skill in QUESTION_BANK and len(questions) < 7:
            questions.append({
                "category": "Additional skills",
                "skill": skill,
                "question": QUESTION_BANK[skill],
                "focus": "Preferred job requirement",
                "answer_tip": (
                    f"Explain what you know about {skill}. "
                    "Be honest about your practical experience."
                )
            })

    # Questions based on missing skills.
    missing = [
        skill for skill in required + preferred
        if skill.lower() not in resume_set
    ]

    questions.extend([
        {
            "category": "Behavioural",
            "skill": "Problem-solving",
            "question": (
                "Tell me about a challenging technical problem "
                "you encountered and how you solved it."
            ),
            "focus": "Problem-solving ability",
            "answer_tip": (
                "Use the STAR method: Situation, Task, Action and Result."
            )
        },
        {
            "category": "Projects",
            "skill": "Project experience",
            "question": (
                "Walk me through a technical project you have worked on. "
                "What was your contribution and what did you learn?"
            ),
            "focus": "Practical experience",
            "answer_tip": (
                "Explain the problem, technology used, your contribution "
                "and the outcome."
            )
        },
        {
            "category": "Career development",
            "skill": "Learning ability",
            "question": (
                "How do you approach learning a technology you have "
                "never used before?"
            ),
            "focus": "Adaptability",
            "answer_tip": (
                "Describe your learning process and how you apply "
                "new knowledge through practical work."
            )
        }
    ])

    return {
        "total_questions": len(questions),
        "questions": questions,
        "missing_skills_to_prepare": missing,
        "preparation_advice": (
            "Prioritise the essential skills you have not yet demonstrated. "
            "Prepare practical examples from your projects and studies."
        )
    }
