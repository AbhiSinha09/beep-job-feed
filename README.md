
# BEEP Job Feed

A Python job feed containing 325 fictional job posts.

## Features
- Fresher job filtering
- Case-insensitive city normalization
- Duplicate job removal
- City-based search
- Role keyword search
- Newest-first sorting

## Run locally

Install dependencies:

pip install -r requirements.txt

Run tests:

python -m pytest -q

Start the API:

uvicorn app:app --reload

## API endpoints

GET /

GET /jobs

GET /jobs?city=Pune&q=analyst

API documentation:

/docs
