
import re

from backend.app.services.resume_analyzer import SKILL_ALIASES


PREFERRED_KEYWORDS = [
    "nice to have",
    "preferred",
    "bonus",
    "advantage",
    "desirable",
    "optional",
    "would be beneficial",
    "an added advantage"
]

REQUIRED_KEYWORDS = [
    "required",
    "requirements",
    "must have",
    "essential",
    "mandatory",
    "minimum qualifications"
]


def find_skills_in_text(text: str) -> list:
    found_skills = []

    for skill, aliases in SKILL_ALIASES.items():
        for alias in aliases:
            pattern = r"(?<!\w)" + re.escape(alias) + r"(?!\w)"

            if re.search(pattern, text, re.IGNORECASE):
                found_skills.append(skill)
                break

    return found_skills


def extract_job_requirements(job_description: str) -> dict:
    required_skills = []
    preferred_skills = []

    current_category = "required"

    for line in job_description.splitlines():
        cleaned = line.strip().lower()

        if not cleaned:
            continue

        if any(keyword in cleaned for keyword in PREFERRED_KEYWORDS):
            current_category = "preferred"

        elif any(keyword in cleaned for keyword in REQUIRED_KEYWORDS):
            current_category = "required"

        skills = find_skills_in_text(line)

        if current_category == "preferred":
            preferred_skills.extend(skills)
        else:
            required_skills.extend(skills)

    # Remove duplicates while preserving order.
    required_skills = list(dict.fromkeys(required_skills))
    preferred_skills = list(dict.fromkeys(preferred_skills))

    # A required skill always takes priority.
    preferred_skills = [
        skill for skill in preferred_skills
        if skill not in required_skills
    ]

    return {
        "required_skills": required_skills,
        "preferred_skills": preferred_skills
    }


def extract_job_skills(job_description: str) -> list:
    requirements = extract_job_requirements(job_description)

    return list(dict.fromkeys(
        requirements["required_skills"]
        + requirements["preferred_skills"]
    ))


def compare_skills(resume_skills: list, job_skills: list) -> dict:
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


def generate_recommendations(
    required_missing: list,
    preferred_missing: list
) -> list:

    recommendations = []

    if required_missing:
        recommendations.append(
            "Prioritise developing these essential skills: "
            + ", ".join(required_missing)
        )

    if preferred_missing:
        recommendations.append(
            "Consider learning these additional preferred skills: "
            + ", ".join(preferred_missing)
        )

    if not required_missing and not preferred_missing:
        recommendations.append(
            "You demonstrate all recognised skills identified in this job description."
        )

    return recommendations


def analyze_job_description(
    resume_skills: list,
    job_description: str
) -> dict:

    requirements = extract_job_requirements(job_description)

    required_skills = requirements["required_skills"]
    preferred_skills = requirements["preferred_skills"]

    resume_set = {skill.lower() for skill in resume_skills}

    matching_required = [
        skill for skill in required_skills
        if skill.lower() in resume_set
    ]

    matching_preferred = [
        skill for skill in preferred_skills
        if skill.lower() in resume_set
    ]

    missing_required = [
        skill for skill in required_skills
        if skill.lower() not in resume_set
    ]

    missing_preferred = [
        skill for skill in preferred_skills
        if skill.lower() not in resume_set
    ]

    # Essential skills receive twice the weight of preferred skills.
    total_weight = (
        len(required_skills) * 2
        + len(preferred_skills)
    )

    achieved_weight = (
        len(matching_required) * 2
        + len(matching_preferred)
    )

    match_percentage = (
        round(achieved_weight / total_weight * 100, 2)
        if total_weight else 0
    )

    matching_skills = matching_required + matching_preferred
    missing_skills = missing_required + missing_preferred

    return {
        "required_skills": required_skills,
        "preferred_skills": preferred_skills,
        "matching_skills": matching_skills,
        "missing_skills": missing_skills,
        "required_missing_skills": missing_required,
        "preferred_missing_skills": missing_preferred,
        "match_percentage": match_percentage,
        "recommendations": generate_recommendations(
            missing_required,
            missing_preferred
        )
    }
