import os

class Config:
    SECRET_KEY = os.environ.get('SECRET_KEY') or 'your-default-secret-key'
    FLASK_APP = 'run.py'
    FLASK_ENV = 'development'  # Change to 'production' in a live environment
    # Add any other app configurations here as needed (e.g., database, API keys)
