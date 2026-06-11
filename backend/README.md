# CareerBoost AI - Part 1 Backend Setup

AI-Powered Placement & Job Preparation Platform backend built with Django, DRF, PostgreSQL, JWT, and Gemini/OpenAI-ready AI helper.

## Apps
- accounts: authentication and profiles
- resumes: resume builder, PDF generation, ATS checks
- interviews: mock interview bot and history
- coding: coding questions and submissions
- aptitude: MCQ tests and results
- jobs: job recommendations and applications
- dashboard: progress summary
- certificates: PDF certificate generator

## Quick Start

```bash
cd backend
python -m venv venv
venv\Scripts\activate  # Windows
pip install -r requirements.txt
copy .env.example .env
python manage.py migrate
python manage.py seed_data
python manage.py createsuperuser
python manage.py runserver
```

## Docker Start

```bash
docker-compose up --build
```

API base URL: `http://127.0.0.1:8000/api/`

## Main API Endpoints

### Auth
- POST `/api/auth/register/`
- POST `/api/auth/login/`
- POST `/api/auth/token/refresh/`
- GET/PUT `/api/auth/profile/`
- POST `/api/auth/logout/`

### Resume
- GET/POST `/api/resumes/`
- GET/PUT/DELETE `/api/resumes/<id>/`
- GET `/api/resumes/<id>/download/`
- POST `/api/resumes/ats-check/`

### Interview
- POST `/api/interviews/start/`
- POST `/api/interviews/<id>/answer/`
- GET `/api/interviews/history/`

### Coding
- GET `/api/coding/questions/`
- POST `/api/coding/submissions/`

### Aptitude
- GET `/api/aptitude/questions/`
- POST `/api/aptitude/submit/`

### Jobs
- GET `/api/jobs/`
- GET `/api/jobs/recommended/`
- POST `/api/jobs/apply/`

### Dashboard
- GET `/api/dashboard/summary/`

### Certificates
- POST `/api/certificates/generate/`
- GET `/api/certificates/<id>/download/`
