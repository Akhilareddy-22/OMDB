from app import create_app
import os

# Create the Flask application
app = create_app()

# This server configuration allows running without using run.py directly
if __name__ == "__main__":
    # Get port from environment variable or default to 8000
    port = int(os.environ.get("PORT", 8000))
    
    # Get host from environment variable or default to localhost
    host = os.environ.get("HOST", "127.0.0.1")
    
    # Run the application
    # Use debug=True for development, False for production
    app.run(
        host=host,
        port=port,
        debug=True  # Set to False in production
    )