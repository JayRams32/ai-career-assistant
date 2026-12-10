
import re


TECHNICAL_SKILLS = [
    "Python", "Java", "JavaScript", "SQL",
    "HTML", "CSS", "FastAPI", "Django",
    "Flask", "Spring Boot", "React", "Node.js",
    "PostgreSQL", "MySQL", "MongoDB", "Git",
    "GitHub", "Docker", "AWS", "Azure",
    "Machine Learning", "Data Analysis",
    "Power BI", "Excel", "C++", "C#", "PHP"
]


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
