
import os

from dotenv import load_dotenv
from openai import OpenAI

load_dotenv()


def generate_resume_feedback(resume_text: str, job_description: str = "") -> str:
    """
    Generate optional AI-powered resume feedback.
    Requires a valid OpenAI API key.
    """

    api_key = os.getenv("OPENAI_API_KEY")

    if not api_key:
        return (
            "AI feedback is currently unavailable because no OpenAI API key "
            "has been configured. Your resume analysis and other platform "
            "features remain available."
        )

    client = OpenAI(api_key=api_key)

    prompt = f"""
    You are an experienced professional career advisor and technical recruiter.

    RESUME:
    {resume_text}

    JOB DESCRIPTION:
    {job_description if job_description else "No specific job description provided."}

    Provide your assessment using these sections:
    1. Overall Resume Assessment
    2. Key Strengths
    3. Weaknesses and Missing Information
    4. Relevant Experience
    5. Skills Gap Analysis
    6. Actionable Recommendations

    Be specific, honest and constructive.
    Do not invent qualifications, skills or experience.
    """

    response = client.chat.completions.create(
        model="gpt-4o-mini",
        messages=[
            {
                "role": "system",
                "content": "You are a professional career advisor and technical recruiter."
            },
            {
                "role": "user",
                "content": prompt
            }
        ],
        temperature=0.4
    )

    return response.choices[0].message.content
