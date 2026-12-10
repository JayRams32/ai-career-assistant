from backend.app.services.job_analyzer import (
    extract_job_skills,
    compare_skills,
    analyze_job_description
)


def test_extract_job_skills():
    description = """
    We are looking for a developer with Python,
    Java, SQL and AWS experience.
    """

    result = extract_job_skills(description)

    assert "Python" in result
    assert "Java" in result
    assert "SQL" in result
    assert "AWS" in result


def test_compare_skills():
    resume_skills = ["Python", "Java", "SQL"]
    job_skills = ["Python", "SQL", "Docker", "AWS"]

    result = compare_skills(resume_skills, job_skills)

    assert result["matching_skills"] == ["Python", "SQL"]
    assert result["missing_skills"] == ["Docker", "AWS"]
    assert result["match_percentage"] == 50.0


def test_analyze_job_description():
    resume_skills = ["Python", "Java", "SQL"]

    description = """
    Required skills:
    Python, SQL, Docker and AWS.
    """

    result = analyze_job_description(resume_skills, description)

    assert "required_skills" in result
    assert "matching_skills" in result
    assert "missing_skills" in result
    assert result["match_percentage"] == 50.0