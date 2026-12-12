# Anju's 2027 Journal
Needs Python 3.8 or newer (3.12 recommended, needed for safe online hosting).

    python -m venv venv
    venv\Scripts\activate        (Mac/Linux: source venv/bin/activate)
    pip install -r requirements.txt
    python manage.py migrate
    python manage.py createsuperuser
    python manage.py runserver

Open http://127.0.0.1:8000 and log in with the account you created.
Your data lives in db.sqlite3 and the media folder. Back both up.

## Putting it online
Use a host with a persistent disk (for example PythonAnywhere). Set DEBUG=0 and
ALLOWED_HOSTS=yourdomain, run `python manage.py collectstatic`, and map /static/
to the staticfiles folder. Never upload .secret_key or db.sqlite3 to GitHub.
