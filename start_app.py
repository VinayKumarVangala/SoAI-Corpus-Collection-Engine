#!/usr/bin/env python3
"""
Quick Start Script for Corpus Collection Engine

This script sets up environment variables for fast startup and runs the application.
"""

import os
import sys
import subprocess

def setup_environment():
    """Set up environment variables for fast startup"""
    
    # Set environment variables for fast startup
    env_vars = {
        'APP_NAME': 'Corpus Collection Engine',
        'APP_ENV': 'development',
        'DEBUG': 'true',
        'LOG_LEVEL': 'INFO',
        'STREAMLIT_SERVER_PORT': '8501',
        'STREAMLIT_SERVER_ADDRESS': 'localhost',
        'DATABASE_PATH': 'data/corpus.db',
        'JSON_FALLBACK_PATH': 'data/contributions.json',
        'UPLOAD_DIR': 'data/uploads',
        'MAX_FILE_SIZE': '10485760',
        'ENABLE_AI_MODELS': 'false',  # Disable AI models for faster startup
        'SKIP_AI_MODELS': 'true',
        'SECRET_KEY': 'dev-secret-key-change-in-production',
        'ENABLE_TRANSLATION': 'false',
        'ENABLE_SUMMARIZATION': 'false',
        'ENABLE_EXPORT_FEATURES': 'true',
        'DEFAULT_LANGUAGE': 'en',
        'SUPPORTED_LANGUAGES': 'en,hi,te,ta,bn,mr,gu,kn,ml,pa',
        'ENABLE_CACHING': 'true',
        'CACHE_TTL': '3600'
    }
    
    # Set environment variables
    for key, value in env_vars.items():
        os.environ[key] = value
    
    print("✅ Environment variables set for fast startup")
    print("🚀 Starting Corpus Collection Engine...")
    print("📱 AI Models: DISABLED (for faster startup)")
    print("🌐 Server: http://localhost:8501")
    print("⏹️  Press Ctrl+C to stop")

def main():
    """Main function to start the application"""
    
    setup_environment()
    
    try:
        # Run the Streamlit app
        subprocess.run([
            sys.executable, '-m', 'streamlit', 'run', 'app/app.py',
            '--server.port', '8501',
            '--server.address', 'localhost'
        ])
    except KeyboardInterrupt:
        print("\n🛑 Application stopped by user")
    except Exception as e:
        print(f"❌ Error starting application: {e}")
        print("💡 Try running: streamlit run app/app.py")

if __name__ == "__main__":
    main()
