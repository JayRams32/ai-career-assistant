from fastapi import FastAPI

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
