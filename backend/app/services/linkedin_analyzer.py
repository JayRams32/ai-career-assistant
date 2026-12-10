
import re

SKILL_ALIASES = {
    "Python": ["python"],
    "Java": ["java"],
    "JavaScript": ["javascript", "js"],
    "SQL": ["sql"],
    "FastAPI": ["fastapi", "fast api"],
    "Django": ["django"],
    "Flask": ["flask"],
    "HTML": ["html"],
    "CSS": ["css"],
    "React": ["react"],
    "Git": ["git"],
    "GitHub": ["github"],
    "Docker": ["docker"],
    "AWS": ["aws"],
    "Azure": ["azure"],
    "PostgreSQL": ["postgresql", "postgres"],
    "MySQL": ["mysql"],
    "MongoDB": ["mongodb"],
    "REST API": ["rest api", "restful api"],
    "C++": ["c++"],
    "C#": ["c#"],
    "PHP": ["php"],
    "Power BI": ["power bi"],
    "Excel": ["excel"],
    "Machine Learning": ["machine learning"],
    "Data Analysis": ["data analysis", "data analytics"]
}


def optimise_linkedin_profile(profile_text: str) -> dict:
    if not profile_text or not profile_text.strip():
        raise ValueError("LinkedIn profile text cannot be empty.")

    text = profile_text.strip()
    lower_text = text.lower()

    detected_skills = []

    for skill, aliases in SKILL_ALIASES.items():
        for alias in aliases:
            pattern = r"(?<!\w)" + re.escape(alias) + r"(?!\w)"

            if re.search(pattern, lower_text):
                detected_skills.append(skill)
                break

    recommendations = []

    if len(text.split()) < 100:
        recommendations.append(
            "Expand your profile with more detail about your experience, projects and achievements."
        )

    if "experience" not in lower_text:
        recommendations.append("Add an Experience section.")

    if "project" not in lower_text:
        recommendations.append("Include practical projects.")

    if "education" not in lower_text:
        recommendations.append("Add your educational background.")

    if not detected_skills:
        recommendations.append("Include relevant technical skills.")

    headline = (
        " | ".join(detected_skills[:3])
        + " | Aspiring Technology Professional"
        if detected_skills
        else "Aspiring Technology Professional | Continuous Learner"
    )

    about = (
        f"I am an aspiring technology professional interested in "
        f"{', '.join(detected_skills[:5]) if detected_skills else 'technology and software development'}.\n\n"
        "I enjoy solving problems, developing practical solutions "
        "and continuously expanding my technical knowledge.\n\n"
        "I am interested in opportunities where I can contribute, "
        "learn and grow through meaningful projects."
    )

    return {
        "headline": headline,
        "about": about,
        "detected_skills": detected_skills,
        "recommendations": recommendations,
        "word_count": len(text.split()),
        "profile_assessment": "Profile content analysed successfully."
    }
