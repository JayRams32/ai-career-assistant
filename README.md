# CareerOS — AI Career Assistant

**A full-stack career development platform for smarter job applications.**

CareerOS helps job seekers analyse their resumes, understand job requirements, prepare for interviews, and improve their LinkedIn profiles.

<p align="center">

**[Live Demo](https://careeros-jay.netlify.app/) · [API Documentation](https://careeros-api-fd93.onrender.com/docs) · [GitHub Repository](https://github.com/JayRams32/ai-career-assistant)**

</p>

## Overview

Finding a job involves more than submitting a CV. Candidates need to understand their strengths, identify skill gaps, prepare for interviews, and present themselves professionally.

CareerOS brings these tasks together in one platform.

## Features

### 01. Resume Analysis
- Upload and analyse PDF resumes.
- Extract contact information and technical skills.
- Identify education, experience, projects, and certifications.
- Generate a structured resume assessment.

### 02. Job Compatibility Analysis
- Compare resume skills against a job description.
- Calculate a weighted compatibility score.
- Identify matching and missing skills.
- Highlight required skills that need improvement.

### 03. Interview Preparation
- Generate technical questions based on job requirements.
- Prepare behavioural interview questions.
- Generate project-related questions.
- Identify areas candidates should study.

### 04. LinkedIn Profile Optimisation
- Analyse pasted LinkedIn profile content.
- Detect technical skills.
- Suggest a professional headline.
- Generate an improved About section.
- Provide profile improvement recommendations.

## Technology Stack

| Area | Technologies |
|---|---|
| Backend | Python, FastAPI |
| Frontend | HTML5, CSS3, JavaScript |
| Resume processing | pypdf |
| Data validation | Pydantic |
| Testing | pytest |
| API documentation | Swagger UI |
| Version control | Git, GitHub |
| Backend hosting | Render |
| Frontend hosting | Netlify |

## Architecture

The application uses a separate frontend and backend.

- **Frontend:** Responsive web interface built with HTML, CSS, and JavaScript.
- **Backend:** REST API built with Python and FastAPI.
- **Processing:** Dedicated services handle resume parsing, skill extraction, job matching, interview preparation, and LinkedIn optimisation.

## Live Deployment

- **Application:** https://careeros-jay.netlify.app/
- **Backend API:** https://careeros-api-fd93.onrender.com
- **API documentation:** https://careeros-api-fd93.onrender.com/docs
- **Health check:** https://careeros-api-fd93.onrender.com/health

*Note: The free Render instance may take a little longer to respond after a period of inactivity.*

## Running Locally

### Requirements
- Python 3.9 or later
- Git
- A modern web browser

### 1. Clone the repository

```bash
git clone https://github.com/JayRams32/ai-career-assistant.git
cd ai-career-assistant
```

### 2. Create and activate a virtual environment

```bash
python3 -m venv .venv
source .venv/bin/activate
```

### 3. Install dependencies

```bash
pip install -r requirements.txt
```

### 4. Start the backend

From the project root:

```bash
python -m uvicorn backend.app.main:app --host 127.0.0.1 --port 8000 --reload
```

Backend: `http://127.0.0.1:8000`

API documentation: `http://127.0.0.1:8000/docs`

### 5. Start the frontend

Open a second terminal:

```bash
cd frontend
python3 -m http.server 5500
```

Open `http://127.0.0.1:5500` in your browser.

For local development, change `API_BASE_URL` in `frontend/js/app.js` to:

```javascript
const API_BASE_URL = "http://127.0.0.1:8000";
```

For the deployed version, use the Render backend URL.

## API Endpoints

| Method | Endpoint | Description |
|---|---|---|
| GET | `/` | API welcome endpoint |
| GET | `/health` | Backend health check |
| POST | `/resume/upload` | Upload and analyse a resume |
| POST | `/jobs/analyze` | Analyse job compatibility |
| POST | `/interview/generate` | Generate interview questions |
| POST | `/linkedin/optimise` | Optimise LinkedIn profile content |
| POST | `/ai/resume-feedback` | Optional OpenAI resume feedback |

## Testing

Run the automated tests from the project root:

```bash
python -m pytest -v
```

## Implementation Notes

CareerOS currently uses structured resume extraction, skill matching, weighted scoring, and rule-based recommendations for its core features.

Resume analysis, job matching, interview preparation, and LinkedIn optimisation do not require paid AI API access.

An optional OpenAI integration is available for AI-generated resume feedback. It requires a valid API key and available API credits.

## Future Improvements

- User authentication and personalised dashboards.
- Resume and job application history.
- Persistent database storage.
- More advanced semantic job matching.
- AI-powered interview simulations.
- Additional career analytics and recommendations.

## Author

**Jay Rams**

Computer Science Student | Aspiring Software Developer

[GitHub](https://github.com/JayRams32)

---

*CareerOS — Helping candidates understand their skills, prepare confidently, and approach opportunities strategically.*