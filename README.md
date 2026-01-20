# Django REST API Practice

This repository contains practice work for building REST APIs using Django and Django REST Framework.

## Features
- Student & Course management
- Real Estate (House & Owner)
- CRUD APIs using ViewSets
- Django Admin integration
- Token-ready API structure

## Tech Stack
- Python
- Django
- Django REST Framework
- SQLite (development)

## Apps
- core
- students
- realestate

## Run Locally

```bash
git clone <repo-url>
cd django1/backend
python -m venv venv
source venv/bin/activate
pip install -r requirements.txt
python manage.py migrate
python manage.py runserver
