# Gym Management System (Django + SQLite)

MCA-I project built only with the allowed stack:
Frontend: HTML, CSS, JavaScript | Backend: Python + Django | Database: SQLite

## Features
- Login, Signup, Forgot password (username + email check), Logout
- Dashboard: total / active / inactive members, expiring in 7 days, joined today, staff and equipment count, plan-wise bars
- Members: add, view all, search (name/email/contact), edit, delete, live filter, auto status (Active / Expiring / Expired)
- Staff: add, view, delete
- Equipment: add, view, delete
- Django admin panel at /admin/

## Run it
```
python -m venv venv
venv\Scripts\activate          (Windows)   |   source venv/bin/activate (Linux/Mac)
pip install -r requirements.txt
python manage.py makemigrations core
python manage.py migrate
python manage.py seed_demo      # optional: creates admin / admin123 + sample data
python manage.py runserver
```
Open http://127.0.0.1:8000/

## Folder structure
```
manage.py
gymproject/   settings.py, urls.py, wsgi.py
core/         models.py, forms.py, views.py, urls.py, admin.py
  templates/core/   HTML pages
  static/core/      css/style.css, js/app.js
  management/commands/seed_demo.py
```

## Membership logic
Monthly = 30 days, Quarterly = 90 days, Yearly = 365 days from join date.
Expiry = join date + plan days. Expiring = 0-7 days left.
