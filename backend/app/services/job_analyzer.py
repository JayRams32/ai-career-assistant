import re

from backend.app.services.resume_analyzer import TECHNICAL_SKILLS


def extract_job_skills(job_description: str) -> list:
    """
    Extract technical skills mentioned in a job description.
    """

    found_skills = []

    for skill in TECHNICAL_SKILLS:
        pattern = r"(?<!\w)" + re.escape(skill) + r"(?!\w)"

        if re.search(pattern, job_description, re.IGNORECASE):
            found_skills.append(skill)

    return found_skills


def compare_skills(resume_skills: list, job_skills: list) -> dict:
    """
    Compare a candidate's skills against job requirements.
    """

    resume_set = {skill.lower() for skill in resume_skills}
    job_set = {skill.lower() for skill in job_skills}

    matching_skills = [
        skill for skill in job_skills
        if skill.lower() in resume_set
    ]

    missing_skills = [
        skill for skill in job_skills
        if skill.lower() not in resume_set
    ]

    match_percentage = (
        round(len(matching_skills) / len(job_skills) * 100, 2)
        if job_skills else 0
    )

    return {
        "matching_skills": matching_skills,
        "missing_skills": missing_skills,
        "match_percentage": match_percentage
    }


def analyze_job_description(
    resume_skills: list,
    job_description: str
) -> dict:
    """
    Analyze a job description against a candidate's resume skills.
    """

    job_skills = extract_job_skills(job_description)

    comparison = compare_skills(resume_skills, job_skills)

    return {
        "required_skills": job_skills,
        "matching_skills": comparison["matching_skills"],
        "missing_skills": comparison["missing_skills"],
        "match_percentage": comparison["match_percentage"]
    }        