@echo off
REM Startup script for OMBS Flask Application
REM This script runs the application without using run.py

echo Starting OMBS Flask Application...

REM Set environment variables
set FLASK_APP=wsgi.py
set FLASK_ENV=development

echo Using Flask development server...
echo Access the application at: http://localhost:8000

REM Start the Flask application using the wsgi.py file
python -m flask run --port 8000 --debug

REM If the above doesn't work, uncomment one of the following alternatives:

REM Alternative 1: Using python directly on server.py
REM python server.py

REM Alternative 2: Using gunicorn (if installed)
REM gunicorn -w 1 -b 127.0.0.1:8000 wsgi:app

REM Alternative 3: Using waitress (Windows-friendly)
REM waitress-serve --host=127.0.0.1 --port=8000 wsgi:app