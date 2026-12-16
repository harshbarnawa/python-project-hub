# Python Project Hub

A basic Django college project submission and review portal. Students register using a roll number, submit a project title, GitHub repository URL and PPT/PPTX file. Teachers view submissions by student, open the GitHub codebase, download the presentation and set the status to Unchecked, Checked or Incomplete. Review is manual; there is no GitHub API integration.

## Stack
Python 3.12, Django 5.2 LTS, HTML/CSS, MySQL/MariaDB via XAMPP and phpMyAdmin. Django's built-in User model handles authentication; `is_staff` distinguishes teachers from students. One Project model links each submission to a student. The database stores file paths, and the actual presentations are stored under `media/` and downloaded through an authenticated view.

## Local setup (Windows CMD)
1. Start Apache and MySQL in XAMPP. Open http://localhost/phpmyadmin/ and run `SELECT VERSION();` in the SQL tab. Django 5.2 requires MariaDB 10.5+ or MySQL 8.0.11+. If XAMPP uses MariaDB 10.4, upgrade the database environment (back up any existing data first). Do not install an unsupported Django version for deployment.
2. Run this SQL in phpMyAdmin:
   ```sql
   CREATE DATABASE python_project_hub CHARACTER SET utf8mb4 COLLATE utf8mb4_unicode_ci;
   ```
3. Open this project folder in VS Code, select Command Prompt and run:
   ```cmd
   py -3.12 -m venv .venv
   .venv\Scripts\activate.bat
   python -m pip install -r requirements.txt
   python manage.py migrate
   python manage.py createsuperuser
   python manage.py runserver
   ```
4. Go to http://127.0.0.1:8000/. Register a student, log in and submit a PPT with a GitHub URL. Log out, then log in as the superuser on Teacher login and update the status. Log in as the student again to see the updated status.

By default the local MySQL connection uses `root`, blank password and port 3306. If different, set `DB_USER`, `DB_PASSWORD`, `DB_PORT`, `DB_HOST` or `DB_NAME` in your terminal before running Django. These local settings are not suitable for internet deployment.

## Tests
`python manage.py test --settings=projecthub.test_settings` uses SQLite temporarily to test application behavior without affecting MySQL. Actual XAMPP integration still requires a local run.

## Main files for viva
- `projects/models.py`: database schema and review status.
- `projects/forms.py`: input validation and forms.
- `projects/views.py`: login, file upload, teacher review and access control.
- `projects/urls.py`: page routing.
- `templates/`: plain HTML Django templates; `static/style.css`: basic design.
- `projecthub/settings.py`: database connection and Django configuration.

Only PPT/PPTX file extensions and a maximum size of 20 MB are checked; file content is not scanned. Teachers should only open trusted presentations and repositories. This is a localhost demonstration, not a production deployment.
