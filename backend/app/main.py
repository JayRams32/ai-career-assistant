
from fastapi import FastAPI, UploadFile, File, HTTPException
from fastapi.middleware.cors import CORSMiddleware
from pydantic import BaseModel
from pathlib import Path
from uuid import uuid4
from typing import Optional
from backend.app.services.interview_analyzer import generate_interview_questions
from backend.app.services.linkedin_analyzer import optimise_linkedin_profile
import tempfile

from backend.app.services.resume_parser import extract_text_from_pdf
from backend.app.services.resume_analyzer import analyze_resume
from backend.app.services.job_analyzer import analyze_job_description
from backend.app.services.ai_service import generate_resume_feedback

class JobAnalysisRequest(BaseModel):
    resume_skills: list[str]
    job_description: str


class ResumeFeedbackRequest(BaseModel):
    resume_text: str
    job_description: Optional[str] = None


class InterviewRequest(BaseModel):
    resume_skills: list[str]
    job_description: str
    resume_text: Optional[str] = None

class LinkedInRequest(BaseModel):
    profile_text: str

app = FastAPI(
    title="AI Career Assistant",
    description="An intelligent career development platform.",
    version="1.0.0"
)

app.add_middleware(
    CORSMiddleware,
    allow_origins=[
        "http://127.0.0.1:5500",
        "http://localhost:5500",
        "https://careeros-jay.netlify.app"
    ],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)


class JobAnalysisRequest(BaseModel):
    resume_skills: list[str]
    job_description: str


class ResumeFeedbackRequest(BaseModel):
    resume_text: str
    job_description: Optional[str] = None


@app.get("/")
def home():
    return {
        "message": "Welcome to AI Career Assistant!",
        "status": "API is running",
        "version": "1.0.0"
    }


@app.get("/health")
def health_check():
    return {"status": "healthy"}


@app.post("/resume/upload")
async def upload_resume(file: UploadFile = File(...)):

    if not file.filename or Path(file.filename).suffix.lower() != ".pdf":
        raise HTTPException(400, "Only PDF files are supported.")

    if file.content_type != "application/pdf":
        raise HTTPException(400, "Please upload a valid PDF file.")

    content = await file.read()

    if not content:
        raise HTTPException(400, "The uploaded file is empty.")

    if len(content) > 5 * 1024 * 1024:
        raise HTTPException(413, "Maximum file size is 5 MB.")

    temp_path = Path(tempfile.gettempdir()) / f"{uuid4()}.pdf"

    try:
        temp_path.write_bytes(content)

        extracted_text = extract_text_from_pdf(str(temp_path))

        if not extracted_text:
            raise HTTPException(
                422,
                "No readable text found in this PDF."
            )

        analysis = analyze_resume(extracted_text)

        return {
            "filename": file.filename,
            "message": "Resume uploaded and analyzed successfully.",
            "extracted_text": extracted_text,
            "analysis": analysis
        }

    except HTTPException:
        raise

    except Exception:
        raise HTTPException(422, "Could not process this PDF.")

    finally:
        temp_path.unlink(missing_ok=True)


@app.post("/jobs/analyze")
def analyze_job(request: JobAnalysisRequest):

    if not request.job_description.strip():
        raise HTTPException(400, "Job description cannot be empty.")

    if not request.resume_skills:
        raise HTTPException(400, "Resume skills cannot be empty.")

    return analyze_job_description(
        request.resume_skills,
        request.job_description
    )


@app.post("/ai/resume-feedback")
def resume_feedback(request: ResumeFeedbackRequest):

    if not request.resume_text.strip():
        raise HTTPException(400, "Resume text cannot be empty.")

    try:
        feedback = generate_resume_feedback(
            request.resume_text,
            request.job_description or ""
        )

        return {
            "status": "success",
            "feedback": feedback
        }

    except Exception as e:
        print(f"AI SERVICE ERROR: {type(e).__name__}: {e}")

        raise HTTPException(
            status_code=502,
            detail="AI resume analysis failed. Check the server logs."
        )

@app.post("/interview/generate")
def generate_interview(request: InterviewRequest):

    if not request.job_description.strip():
        raise HTTPException(
            status_code=400,
            detail="Job description cannot be empty."
        )

    if not request.resume_skills:
        raise HTTPException(
            status_code=400,
            detail="Resume skills cannot be empty."
        )

    return generate_interview_questions(
        request.resume_skills,
        request.job_description,
        request.resume_text or ""
    )

@app.post("/linkedin/optimise")
def optimise_linkedin(request: LinkedInRequest):
    if not request.profile_text.strip():
        raise HTTPException(
            status_code=400,
            detail="LinkedIn profile text cannot be empty."
        )

    return optimise_linkedin_profile(request.profile_text)