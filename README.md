# OMBS - Online Movie Database System

## Project Overview
This is a Flask-based web application for searching and managing movies using the OMDB API.

## Frontend Connection Guide (Without run.py)

### Prerequisites
- Python 3.7 or higher
- pip package manager

### Installation

1. Clone or download the project to your local machine
2. Navigate to the project directory:
   ```bash
   cd C:\Users\bharath reddy A\Desktop\OMBS 1
   ```

3. Create a virtual environment (recommended):
   ```bash
   python -m venv venv
   venv\Scripts\activate  # On Windows
   ```

4. Install dependencies:
   ```bash
   pip install -r requirements.txt
   ```

### Running the Application (Without run.py)

You have several options to connect the frontend without using run.py:

#### Option 1: Using Flask Command
```bash
set FLASK_APP=wsgi.py
flask run --port 8000
```

Or on Linux/Mac:
```bash
export FLASK_APP=wsgi.py
flask run --port 8000
```

#### Option 2: Using Python Directly
```bash
python server.py
```

#### Option 3: Using the Connection Script
```bash
python connect_frontend.py
```
This script provides an interactive menu to select how you want to run the application.

#### Option 4: Using the Batch Script (Windows)
```bash
start_server.bat
```

#### Option 5: Using Gunicorn (Production)
```bash
gunicorn -w 4 -b 0.0.0.0:8000 wsgi:app
```

#### Option 6: Using Waitress (Windows Production)
```bash
waitress-serve --host=0.0.0.0 --port=8000 wsgi:app
```

### Accessing the Application
After starting the server, open your browser and go to:
- http://localhost:8000/

### Application Features
- **Home Page**: Main search interface
- **Search**: Find movies via OMDB API
- **Login/Signup**: User authentication
- **Admin Dashboard**: For admin users only
- **Movie Management**: Add and view movies

### Database
The application uses SQLite database stored as `omdb.db` in the `instance` folder.

### API Key
The application uses a default OMDB API key (`596e3184`). For better performance, you can set your own via environment variable:
```bash
set OMDB_API_KEY=your_api_key_here
```

### Project Structure
```
OMBS 1/
├── app/                    # Flask application
│   ├── __init__.py        # Application factory
│   ├── routes.py          # All routes and endpoints
│   ├── models.py          # Database models
│   └── schemas.py         # Marshmallow schemas (if any)
├── templates/             # HTML templates
├── static/                # CSS, JS, images
├── instance/              # Database files
├── config.py              # Configuration settings
├── wsgi.py               # WSGI application entry point
├── server.py             # Alternative server entry point
├── connect_frontend.py   # Frontend connection script
├── DEPLOYMENT_GUIDE.md   # Detailed deployment guide
├── start_server.bat      # Windows startup script
└── requirements.txt      # Python dependencies
```

### Troubleshooting
- If you get import errors, ensure you're running from the correct directory
- Make sure all dependencies are installed: `pip install -r requirements.txt`
- Verify that the `templates` and `static` folders are in the correct location
- Ensure the database is accessible in the `instance` folder

### Environment Variables
- `FLASK_APP`: Set to `wsgi.py`
- `FLASK_ENV`: Set to `development` or `production`
- `SECRET_KEY`: Your Flask secret key
- `DATABASE_URL`: Database connection string (default: `sqlite:///omdb.db`)
- `OMDB_API_KEY`: OMDB API key (default: `596e3184`)