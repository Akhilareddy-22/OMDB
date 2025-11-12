# Application Deployment Guide
# Connecting the frontend properly without using run.py

## Method 1: Using Flask's built-in server (for development)
To run your Flask application without using run.py, you can directly execute the app module:

1. Make sure you're in the project directory: C:\Users\bharath reddy A\Desktop\OMBS 1
2. Run: `python -m flask run --port 8000`
   Or: `flask run --debug --port 8000`

Make sure you have set the FLASK_APP environment variable:
```bash
set FLASK_APP=wsgi.py
flask run --debug --port 8000
```

## Method 2: Using Gunicorn (recommended for production)
1. Install gunicorn: `pip install gunicorn`
2. Run: `gunicorn -w 4 -b 0.0.0.0:8000 wsgi:app`

## Method 3: Using Waitress (Windows-friendly WSGI server)
1. Install waitress: `pip install waitress`
2. Run: `waitress-serve --host=0.0.0.0 --port=8000 wsgi:app`

## Method 4: Using Python's http.server for static files only
For static file serving only (not recommended for full app):
```bash
cd C:\Users\bharath reddy A\Desktop\OMBS 1
python -m http.server 8000
```

## Method 5: Using your application directly in Python
You can also run your application directly using Python code:

```python
from app import create_app
import os

app = create_app()

if __name__ == "__main__":
    port = int(os.environ.get("PORT", 8000))
    app.run(host='0.0.0.0', port=port, debug=True)
```

Save this as a new file `server.py` in your project root.

## Environment Configuration
Make sure your environment variables are set:
```bash
# For Windows Command Prompt
set FLASK_APP=wsgi.py
set FLASK_ENV=development
set SECRET_KEY=your-secret-key
set DATABASE_URL=sqlite:///omdb.db
set OMDB_API_KEY=596e3184
```

## Running the Application
To connect the frontend properly:

1. Make sure all dependencies are installed:
   ```bash
   pip install -r requirements.txt
   ```

2. Set up your environment (if not already done):
   ```bash
   set FLASK_APP=wsgi.py
   ```

3. Run the application using any of the methods above.

## Troubleshooting
- If you get import errors, make sure you are in the correct directory
- Make sure all required packages are installed in requirements.txt
- Ensure your database file (omdb.db) exists in the instance folder
- Check that static files (CSS, images) are accessible from the /static route

## Testing the Frontend Connection
After starting the server, visit:
http://localhost:8000/

You should see your application with:
- Proper styling from style.css
- All navigation links working
- Functional search form
- Login/signup pages accessible
- Admin page available for admin users

Your application is structured as follows:
- App: Flask application in app/__init__.py
- Routes: All routes in app/routes.py
- Templates: HTML files in templates/ folder
- Static files: CSS, images in static/ folder
- Models: Database models in app/models.py
- Schemas: (if any) in app/schemas.py