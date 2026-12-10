
from fastapi import FastAPI
from jobfeed.feed import load, search

app = FastAPI(
    title="BEEP Job Feed API",
    description="Search fresher job opportunities",
    version="1.0.0"
)

# Load jobs when the application starts
jobs = load()


@app.get("/")
def home():
    return {
        "message": "Welcome to BEEP Job Feed API",
        "available_endpoint": "/jobs"
    }


@app.get("/jobs")
def get_jobs(city: str = None, q: str = None):
    results = search(
        jobs,
        city=city,
        role_contains=q,
        fresher_only=True
    )

    return {
        "total": len(results),
        "jobs": results
    }
