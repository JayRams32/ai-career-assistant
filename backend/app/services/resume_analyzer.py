
import re


SKILL_ALIASES = {
    "Python": ["python"],
    "Java": ["java"],
    "JavaScript": ["javascript", "js"],
    "SQL": ["sql", "structured query language"],
    "HTML": ["html", "html5"],
    "CSS": ["css", "css3"],
    "FastAPI": ["fastapi", "fast api"],
    "Django": ["django"],
    "Flask": ["flask"],
    "Spring Boot": ["spring boot"],
    "React": ["react", "react.js"],
    "Node.js": ["node.js", "nodejs"],
    "PostgreSQL": ["postgresql", "postgres"],
    "MySQL": ["mysql"],
    "MongoDB": ["mongodb"],
    "Git": ["git"],
    "GitHub": ["github"],
    "Docker": ["docker", "containerization"],
    "AWS": ["aws", "amazon web services"],
    "Azure": ["azure", "microsoft azure"],
    "Machine Learning": ["machine learning", "ml"],
    "Data Analysis": ["data analysis", "data analytics"],
    "Power BI": ["power bi"],
    "Excel": ["excel", "microsoft excel"],
    "C++": ["c++"],
    "C#": ["c#"],
    "PHP": ["php"],
    "REST API": ["rest api", "rest apis", "restful api", "restful apis"],
    "API Development": ["api development", "building apis"],
    "Database Management": [
        "database management",
        "database administration",
        "database design"
    ],
}


TECHNICAL_SKILLS = list(SKILL_ALIASES.keys())


SECTION_HEADINGS = {
    "education": [
        "education", "academic background",
        "educational background", "qualifications"
    ],
    "experience": [
        "experience", "work experience",
        "employment history", "professional experience"
    ],
    "certifications": [
        "certifications", "certificates",
        "professional certifications"
    ],
    "projects": [
        "projects", "personal projects",
        "academic projects", "technical projects"
    ]
}


def extract_contact_information(text: str) -> dict:
    email_pattern = (
        r"\b[A-Za-z0-9._%+-]+@[A-Za-z0-9.-]+\.[A-Za-z]{2,}\b"
    )
    phone_pattern = r"(?<!\w)(?:\+?\d[\d\s().-]{7,}\d)(?!\w)"

    emails = re.findall(email_pattern, text)
    phone_numbers = re.findall(phone_pattern, text)

    return {
        "email": emails[0] if emails else None,
        "phone": phone_numbers[0].strip() if phone_numbers else None
    }


def extract_skills(text: str) -> list:
    found_skills = []

    for skill, aliases in SKILL_ALIASES.items():
        for alias in aliases:
            pattern = r"(?<!\w)" + re.escape(alias) + r"(?!\w)"

            if re.search(pattern, text, re.IGNORECASE):
                found_skills.append(skill)
                break

    return found_skills


def identify_section_heading(line: str):
    cleaned_line = re.sub(r"[:\-\s]+$", "", line.strip().lower())

    for section, headings in SECTION_HEADINGS.items():
        if cleaned_line in headings:
            return section

    return None


def extract_resume_sections(text: str) -> dict:
    sections = {
        "education": [],
        "experience": [],
        "certifications": [],
        "projects": []
    }

    current_section = None

    for line in text.splitlines():
        heading = identify_section_heading(line)

        if heading:
            current_section = heading
            continue

        if current_section and line.strip():
            sections[current_section].append(line.strip())

    return {
        section: "\n".join(content)
        for section, content in sections.items()
    }


def analyze_resume(text: str) -> dict:
    return {
        "contact_information": extract_contact_information(text),
        "technical_skills": extract_skills(text),
        "resume_sections": extract_resume_sections(text),
        "word_count": len(text.split())
    }
