from backend.app.services.resume_analyzer import (
    extract_contact_information,
    extract_skills,
    extract_resume_sections,
    analyze_resume
)


def test_extract_contact_information():
    text = "Email: jay@example.com Phone: +27 82 123 4567"

    result = extract_contact_information(text)

    assert result["email"] == "jay@example.com"
    assert result["phone"] is not None


def test_extract_skills():
    text = "Experienced in Python, Java and PostgreSQL."

    result = extract_skills(text)

    assert "Python" in result
    assert "Java" in result
    assert "PostgreSQL" in result


def test_extract_resume_sections():
    text = """
    EDUCATION
    Bachelor of Computer Science

    EXPERIENCE
    Junior Developer

    PROJECTS
    AI Career Assistant
    """

    result = extract_resume_sections(text)

    assert "Bachelor of Computer Science" in result["education"]
    assert "Junior Developer" in result["experience"]
    assert "AI Career Assistant" in result["projects"]


def test_analyze_resume():
    text = "Python developer with SQL experience."

    result = analyze_resume(text)

    assert "contact_information" in result
    assert "technical_skills" in result
    assert "resume_sections" in result
    assert result["word_count"] == 5