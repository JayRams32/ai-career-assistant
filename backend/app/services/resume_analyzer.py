
import re


TECHNICAL_SKILLS = [
    "Python",
    "Java",
    "JavaScript",
    "SQL",
    "HTML",
    "CSS",
    "FastAPI",
    "Django",
    "Flask",
    "Spring Boot",
    "React",
    "Node.js",
    "PostgreSQL",
    "MySQL",
    "MongoDB",
    "Git",
    "GitHub",
    "Docker",
    "AWS",
    "Azure",
    "Machine Learning",
    "Data Analysis",
    "Power BI",
    "Excel",
    "C++",
    "C#",
    "PHP"
]


def extract_contact_information(text: str) -> dict:
    email_pattern = r"\b[A-Za-z0-9._%+-]+@[A-Za-z0-9.-]+\.[A-Za-z]{2,}\b"

    phone_pattern = r"(?<!\w)(?:\+?\d[\d\s().-]{7,}\d)(?!\w)"

    emails = re.findall(email_pattern, text)
    phone_numbers = re.findall(phone_pattern, text)

    return {
        "email": emails[0] if emails else None,
        "phone": phone_numbers[0].strip() if phone_numbers else None
    }


def extract_skills(text: str) -> list:
    found_skills = []

    for skill in TECHNICAL_SKILLS:
        pattern = r"(?<!\w)" + re.escape(skill) + r"(?!\w)"

        if re.search(pattern, text, re.IGNORECASE):
            found_skills.append(skill)

    return found_skills


def analyze_resume(text: str) -> dict:
    contact_information = extract_contact_information(text)
    skills = extract_skills(text)

    return {
        "contact_information": contact_information,
        "technical_skills": skills,
        "word_count": len(text.split())
    }
