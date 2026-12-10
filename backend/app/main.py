
from fastapi import FastAPI, UploadFile, File, HTTPException
from pathlib import Path
from uuid import uuid4
import tempfile

from backend.app.services.resume_parser import extract_text_from_pdf
from backend.app.services.resume_analyzer import analyze_resume


app = FastAPI(
    title="AI Career Assistant",
    description="An intelligent career development platform.",
    version="1.0.0"
)


@app.get("/")
def home():
    return {
        "message": "Welcome to AI Career Assistant!",
        "status": "API is running",
        "version": "1.0.0"
    }


@app.get("/health")
def health_check():
    return {
        "status": "healthy"
    }


@app.post("/resume/upload")
async def upload_resume(file: UploadFile = File(...)):

    if not file.filename or Path(file.filename).suffix.lower() != ".pdf":
        raise HTTPException(
            status_code=400,
            detail="Only PDF files are supported."
        )

    if file.content_type != "application/pdf":
        raise HTTPException(
            status_code=400,
            detail="Please upload a valid PDF file."
        )

    content = await file.read()

    if not content:
        raise HTTPException(
            status_code=400,
            detail="The uploaded file is empty."
        )

    if len(content) > 5 * 1024 * 1024:
        raise HTTPException(
            status_code=413,
            detail="Maximum file size is 5 MB."
        )

    temp_path = Path(tempfile.gettempdir()) / f"{uuid4()}.pdf"

    try:
        temp_path.write_bytes(content)

        extracted_text = extract_text_from_pdf(str(temp_path))

        if not extracted_text:
            raise HTTPException(
                status_code=422,
                detail="No readable text found in this PDF."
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
        raise HTTPException(
            status_code=422,
            detail="Could not process this PDF."
        )

    finally:
        temp_path.unlink(missing_ok=True)
