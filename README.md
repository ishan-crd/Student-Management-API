# Student Management API - Django REST Framework

A simple Django REST Framework project for managing student data with various API endpoints.
(Ishan Gupta 23517065)

## Setup Instructions

### 1. Install Dependencies

```bash
pip install django djangorestframework djangorestframework-xml
```

### 2. Run Migrations

```bash
python3 manage.py makemigrations api
python3 manage.py migrate
```

### 3. Load Sample Data (8 students)

```bash
python3 manage.py load_sample_data
```

### 4. Start the Server

```bash
python3 manage.py runserver
```

Server runs at: http://127.0.0.1:8000/

---

## API Endpoints & Example URLs

### 1. Student Result — `/api/result/<roll>/`

Get a student's result with total marks, percentage, grade, and class rank.

```
GET http://127.0.0.1:8000/api/result/1/
GET http://127.0.0.1:8000/api/result/1/?format=xml
GET http://127.0.0.1:8000/api/result/1/?fields=name,percentage,grade
GET http://127.0.0.1:8000/api/result/1/?fields=name,subjects.python
GET http://127.0.0.1:8000/api/result/99/          → 404 not found
GET http://127.0.0.1:8000/api/result/1/?format=csv → 400 invalid format
```

### 2. Performance Filter — `/api/performance/`

Filter students by performance level, percentage range, and course.

```
GET http://127.0.0.1:8000/api/performance/
GET http://127.0.0.1:8000/api/performance/?performance=good
GET http://127.0.0.1:8000/api/performance/?performance=average
GET http://127.0.0.1:8000/api/performance/?min_percentage=60&max_percentage=85
GET http://127.0.0.1:8000/api/performance/?course=Computer Science
GET http://127.0.0.1:8000/api/performance/?performance=good&course=Computer Science
GET http://127.0.0.1:8000/api/performance/?min_percentage=90&max_percentage=50  → 400 error
```

### 3. Subject Details — `/api/subjects/<roll>/`

Get subject analysis for a student.

```
GET http://127.0.0.1:8000/api/subjects/1/
GET http://127.0.0.1:8000/api/subjects/1/?include=first,last
GET http://127.0.0.1:8000/api/subjects/1/?include=alpha
GET http://127.0.0.1:8000/api/subjects/1/?include=first,alpha
GET http://127.0.0.1:8000/api/subjects/1/?include=invalid  → 400 error
```

### 4. Search, Sort, Group & Paginate — `/api/students/search/`

Search students with sorting, grouping, and pagination.

```
GET http://127.0.0.1:8000/api/students/search/?name=sharma
GET http://127.0.0.1:8000/api/students/search/?city=Mumbai
GET http://127.0.0.1:8000/api/students/search/?sort=name
GET http://127.0.0.1:8000/api/students/search/?sort=-percentage
GET http://127.0.0.1:8000/api/students/search/?sort=name,-roll
GET http://127.0.0.1:8000/api/students/search/?group_by=course
GET http://127.0.0.1:8000/api/students/search/?page=1&limit=2
GET http://127.0.0.1:8000/api/students/search/?page=2&limit=3
GET http://127.0.0.1:8000/api/students/search/?name=a&sort=-percentage&page=1&limit=3
```

---

## Project Structure

```
django-assignment/
├── manage.py
├── student_project/
│   ├── settings.py
│   ├── urls.py
│   └── wsgi.py
├── api/
│   ├── models.py          # Student model
│   ├── views.py           # All API views (function-based)
│   ├── urls.py            # API URL routes
│   └── management/
│       └── commands/
│           └── load_sample_data.py
├── db.sqlite3
└── README.md
```
# Student-Management-API
