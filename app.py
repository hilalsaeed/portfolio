import os
import logging
from flask import Flask
from flask_mail import Mail

# Set up logging
logging.basicConfig(level=logging.DEBUG)

# Create the Flask app
app = Flask(__name__)
app.secret_key = os.environ.get("SESSION_SECRET", "dev-secret-key-change-in-production")

# Load mail config
app.config.from_pyfile("config.py")
mail = Mail(app)

# Import routes after app and mail are ready
from routes import *