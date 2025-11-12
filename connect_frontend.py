#!/usr/bin/env python3
"""
Frontend Connection Script for OMBS Application

This script provides multiple methods to run your Flask application
without using run.py, with various options for development and production.
"""

import sys
import os
import subprocess
import webbrowser


def check_dependencies():
    """Check if required packages are installed."""
    required_packages = [
        'flask',
        'flask-sqlalchemy',
        'flask-migrate',
        'marshmallow',
        'requests'
    ]
    
    missing_packages = []
    for package in required_packages:
        try:
            __import__(package.replace('-', '_'))
        except ImportError:
            missing_packages.append(package)
    
    if missing_packages:
        print(f"Missing packages: {', '.join(missing_packages)}")
        print("Please install them using: pip install -r requirements.txt")
        return False
    return True


def run_with_flask():
    """Run using Flask's built-in server."""
    os.environ['FLASK_APP'] = 'wsgi.py'
    os.environ['FLASK_ENV'] = 'development'
    
    try:
        subprocess.run([sys.executable, '-m', 'flask', 'run', '--port', '8000', '--debug'])
    except KeyboardInterrupt:
        print("\nServer stopped by user.")


def run_with_python():
    """Run using Python directly."""
    try:
        subprocess.run([sys.executable, 'server.py'])
    except KeyboardInterrupt:
        print("\nServer stopped by user.")


def run_with_gunicorn():
    """Run using Gunicorn (if available)."""
    try:
        subprocess.run(['gunicorn', '-w', '4', '-b', '0.0.0.0:8000', 'wsgi:app'])
    except FileNotFoundError:
        print("Gunicorn not found. Install it with: pip install gunicorn")
        return False
    except KeyboardInterrupt:
        print("\nServer stopped by user.")
    return True


def run_with_waitress():
    """Run using Waitress (Windows-friendly)."""
    try:
        subprocess.run(['waitress-serve', '--host=0.0.0.0', '--port=8000', 'wsgi:app'])
    except FileNotFoundError:
        print("Waitress not found. Install it with: pip install waitress")
        return False
    except KeyboardInterrupt:
        print("\nServer stopped by user.")
    return True


def main():
    """Main function to run the application."""
    print("OMBS Flask Application - Frontend Connection")
    print("=" * 50)
    
    # Check if we're in the correct directory
    required_files = ['wsgi.py', 'app/__init__.py', 'templates/index.html']
    for file in required_files:
        if not os.path.exists(file):
            print(f"Error: Required file {file} not found. Make sure you're in the correct directory.")
            return
    
    if not check_dependencies():
        return
    
    print("\nAvailable methods to run the application:")
    print("1. Flask built-in server (Recommended for development)")
    print("2. Python directly")
    print("3. Gunicorn (if installed)")
    print("4. Waitress (Windows-friendly, if installed)")
    
    choice = input("\nSelect method (1-4, default 1): ").strip() or "1"
    
    if choice == "1":
        print("\nStarting Flask development server...")
        print("Access your application at: http://localhost:8000")
        run_with_flask()
    elif choice == "2":
        print("\nStarting server with Python...")
        print("Access your application at: http://localhost:8000")
        run_with_python()
    elif choice == "3":
        print("\nStarting with Gunicorn...")
        print("Access your application at: http://localhost:8000")
        run_with_gunicorn()
    elif choice == "4":
        print("\nStarting with Waitress...")
        print("Access your application at: http://localhost:8000")
        run_with_waitress()
    else:
        print("Invalid choice. Using default method (Flask).")
        run_with_flask()


if __name__ == "__main__":
    main()