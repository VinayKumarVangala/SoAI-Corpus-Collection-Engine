"""
Corpus Collection Engine - Main Entry Point

This file serves as the main entry point for the Streamlit application,
particularly for deployment on Hugging Face Spaces.

For local development, you can run:
    streamlit run app/app.py

For Hugging Face Spaces deployment, this file will be used as the entry point.
"""

import sys
import os

# Add the app directory to the Python path
sys.path.insert(0, os.path.join(os.path.dirname(__file__), 'app')) 

# Import and run the main application from the app directory
from app import main

if __name__ == "__main__":
    main()
