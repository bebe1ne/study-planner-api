# Study Planner API

A backend API built with **Django** and **Django REST Framework** that allows a user to manage:

- Subjects (e.g., Math, Physics)
- Tasks (e.g., “Finish chapter 1”)
- Study Sessions (e.g., “Study Math for 60 minutes”)

Each user has **their own** subjects, tasks, and sessions.  
The API is fully authenticated and permission-protected.

---

## Tech Stack

- Python
- Django
- Django REST Framework
- DRF Token Authentication
- SQLite (default Django DB)

---

## Setup & Installation

```bash
# Clone the repository
git clone <your-repo-url>
cd study_planner_project  # or your project folder

# Create and activate virtual environment
python -m venv venv
venv\Scripts\activate  # Windows
# source venv/bin/activate  # Mac/Linux

# Install dependencies
pip install -r requirements.txt  # if you created one
# or
pip install django djangorestframework djangorestframework-authtoken
Apply migrations and create a superuser:

python manage.py migrate
python manage.py createsuperuser
Run the development server:

python manage.py runserver
The API will be available at:
http://127.0.0.1:8000/api/

Authentication
This API uses Token Authentication.

Get Token
Endpoint

POST /api/auth/token/

Body (form-data or x-www-form-urlencoded):

username: BebeYSL
password: *********
Response

{
  "token": "3c500ef088102c262745688648ead7409c04e7a1"
}
Use this token in the Authorization header for all other endpoints:

Authorization: Token 3c500ef088102c262745688648ead7409c04e7a1
API Endpoints
Base URL for all endpoints: /api/

1. Subjects
List Subjects
Method: GET
URL: /api/subjects/
Auth: required
Response example:

[
  {
        "id": 5,
        "name": "English",
        "description": "Self-Confidence and Public Speaking",
        "created_at": "2026-01-04T09:59:20.544881Z"
    },
    {
        "id": 4,
        "name": "PE",
        "description": "Brazillian Ju-Jitsu",
        "created_at": "2026-01-04T09:58:23.289017Z"
    },
    {
        "id": 3,
        "name": "Chemistry",
        "description": "Organic Compounds",
        "created_at": "2026-01-04T09:57:37.440422Z"
    },
    {
        "id": 2,
        "name": "Physics",
        "description": "Laws of ThermoDynamics",
        "created_at": "2026-01-04T09:56:27.271483Z"
    },
    {
        "id": 1,
        "name": "Math",
        "description": "Algebra and geometry",
        "created_at": "2026-01-04T09:54:25.782911Z"
    }
]
Create Subject
Method: POST
URL: /api/subjects/
Auth: required
Request body:

{
  "name": "Physics",
  "description": "Laws of Thermodynamics"
}
Responses:

201 Created → with created subject JSON
400 Bad Request → on validation error
Subject Detail / Update / Delete
URLs:
GET /api/subjects/{id}/
PUT /api/subjects/{id}/
PATCH /api/subjects/{id}/
DELETE /api/subjects/{id}/
Auth: required
Permissions: only the owner (creator) can access/modify/delete.
2. Tasks
Each task belongs to a user and can optionally be linked to a subject.

Fields include:

title
description
due_date (optional)
is_completed
priority (low, medium, high)
subject (optional, foreign key)
created_at
List Tasks
Method: GET
URL: /api/tasks/
Auth: required
Create Task
Method: POST
URL: /api/tasks/
Auth: required
Request body example:

{
  "title": "Finish chapter 1",
  "description": "Exercises 1-10",
  "priority": "high",
  "subject": 1
}
You can also send due_date:

{
  "title": "Submit assignment",
  "description": "Essay on WW2",
  "priority": "medium",
  "due_date": "2026-01-10",
  "subject": 2
}
Validation rule:

due_date cannot be in the past.
On invalid date, you get:
{
  "due_date": [
    "Due date cannot be in the past."
  ]
}
Task Detail / Update / Delete
URLs:
GET /api/tasks/{id}/
PUT /api/tasks/{id}/
PATCH /api/tasks/{id}/
DELETE /api/tasks/{id}/
Auth: required
Permissions: only the owner can access/modify/delete.
3. Study Sessions
Study sessions represent actual time spent studying a specific subject.

Fields:

subject (ForeignKey to Subject)
date
duration_minutes
notes
created_at
List Study Sessions
Method: GET
URL: /api/sessions/
Auth: required
Create Study Session
Method: POST
URL: /api/sessions/
Auth: required
Request body example:

{
  "subject": 1,
  "date": "2026-01-05",
  "duration_minutes": 60,
  "notes": "Reviewed basics"
}
Session Detail / Update / Delete
URLs:
GET /api/sessions/{id}/
PUT /api/sessions/{id}/
PATCH /api/sessions/{id}/
DELETE /api/sessions/{id}/
Auth: required
Permissions: only the owner can access/modify/delete.
Permissions & Security
Global default permission: IsAuthenticated
→ all API endpoints require authentication.
Custom permission: IsOwner
Only allows access to objects where object.user == request.user.
Applied on Subjects, Tasks, and StudySessions viewsets.
Common status codes:

200 OK – successful GET/PUT/PATCH/DELETE
201 Created – successful POST
400 Bad Request – validation errors
401 Unauthorized – missing/invalid token
403 Forbidden – trying to access another user’s data
404 Not Found – non-existing object
Logging & Error Handling
Basic logging is configured in settings.py:

Warnings and errors are logged to django_warnings.log in the project root.
This helps track server-side issues during development and debugging.
Example configuration (in settings.py):

LOGGING = {
    'version': 1,
    'disable_existing_loggers': False,
    'handlers': {
        'file': {
            'level': 'WARNING',
            'class': 'logging.FileHandler',
            'filename': os.path.join(BASE_DIR, 'django_warnings.log'),
        },
    },
    'loggers': {
        'django': {
            'handlers': ['file'],
            'level': 'WARNING',
            'propagate': True,
        },
        'django.request': {
            'handlers': ['file'],
            'level': 'WARNING',
            'propagate': False,
        },
    },
}
Git & Project History
The project is version-controlled with Git.
Commits are made in small, meaningful steps, for example:

feat: initialize django project and planner app
feat: add models for Subject, Task, and StudySession
feat: add DRF viewsets and routes for planner API
feat: add token authentication and permissions
feat: add due_date validation for Task
docs: add API documentation
This shows clear progress and code evolution over time.

Notes for Reviewers / Instructors
The API is RESTful and organized using DRF ModelViewSets and routers.
Authentication is handled via DRF Token Authentication.
Data access is scoped per user using:
request.user in get_queryset
A custom IsOwner permission class.
Validation (e.g., due_date not in past) demonstrates error handling.
Logging is configured to record warnings and errors to a log file.
API documentation (this README) includes:
Endpoints
Methods
Example request/response bodies
Important status codes and permission rules.