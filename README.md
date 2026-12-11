# CareerOS — AI Career Assistant

A full-stack career analysis platform that helps job seekers understand their resume, evaluate job compatibility, prepare for interviews, and improve their LinkedIn profiles.

Built with Python, FastAPI, HTML, CSS, and JavaScript.

## Features

### 1. Resume Analysis
- Upload PDF resumes.
- Extract contact information and technical skills.
- Identify education, experience, projects, and certifications.
- Receive a structured resume assessment.

### 2. Job Compatibility Analysis
- Compare resume skills against a job description.
- Calculate a weighted compatibility score.
- Identify matching and missing skills.
- Highlight required skills that need improvement.

### 3. Interview Preparation
- Generate technical interview questions based on job requirements.
- Prepare behavioural questions.
- Generate project-related questions.
- Help candidates identify areas to study.

### 4. LinkedIn Profile Optimisation
- Analyse pasted LinkedIn profile content.
- Detect technical skills.
- Suggest a stronger professional headline.
- Generate an improved About section.
- Provide recommendations for profile improvement.

## Technology Stack

| Area | Technology |
|---|---|
| Backend | Python, FastAPI |
| Frontend | HTML5, CSS3, JavaScript |
| Resume processing | pypdf |
| Data validation | Pydantic |
| Testing | pytest |
| API documentation | Swagger UI |
| Version control | Git and GitHub |

## Project Structure

```text
ai-career-assistant/
│
├── backend/
│   ├── app/
│   │   ├── main.py
│   │   └── services/
│   │       ├── resume_parser.py
│   │       ├── resume_analyzer.py
│   │       ├── job_analyzer.py
│   │       ├── ai_service.py
│   │       ├── interview_analyzer.py
│   │       └── linkedin_analyzer.py
│   │
│   └── tests/
│
├── frontend/
│   ├── index.html
│   ├── css/
│   │   └── style.css
│   └── js/
│       └── app.js
│
├── docs/
├── .gitignore
└── README.md
```

## Getting Started

### Requirements

- Python 3.9 or later
- Git
- A modern web browser

### 1. Clone the repository

```bash
git clone https://github.com/JayRams32/ai-career-assistant.git
cd ai-career-assistant
```

### 2. Create a virtual environment

```bash
python3 -m venv .venv
source .venv/bin/activate
```

### 3. Install dependencies

```bash
pip install fastapi uvicorn python-multipart pypdf python-dotenv openai pytest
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
cd ~/DeveloperJ/ai-career-assistant/frontend
python3 -m http.server 5500
```

Open the application:

`http://127.0.0.1:5500`

## API Endpoints

| Method | Endpoint | Description |
|---|---|---|
| GET | `/` | API welcome endpoint |
| GET | `/health` | Backend health check |
| POST | `/resume/upload` | Upload and analyse a resume |
| POST | `/jobs/analyze` | Analyse job compatibility |
| POST | `/interview/generate` | Generate interview questions |
| POST | `/linkedin/optimise` | Optimise LinkedIn profile content |
| POST | `/ai/resume-feedback` | Optional OpenAI-powered resume feedback |

## Running Tests

From the project root:

```bash
python -m pytest -v
```

## Implementation Notes

CareerOS combines structured resume extraction, skill matching, and rule-based recommendations.

The current resume, job matching, interview preparation, and LinkedIn optimisation features run locally without requiring paid AI API access.

The optional OpenAI feedback endpoint requires a valid API key and available API credits.

## Future Improvements

- User authentication and personalised dashboards.
- Resume and job application history.
- Persistent database storage.
- More advanced semantic job matching.
- AI-powered interview simulations.
- Deployment with a public application URL.

## Author

**Jay Rams**

Computer Science Student | Aspiring Software Developer

GitHub: [JayRams32](https://github.com/JayRams32)

---

*CareerOS — Helping candidates understand their skills, prepare confidently, and approach opportunities strategically.*