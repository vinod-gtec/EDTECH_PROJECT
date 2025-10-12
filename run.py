#!/usr/bin/env python3
"""
EduMCP Backend Runner
Simple script to start the EduMCP backend server
"""

import os
import sys
from pathlib import Path

def main():
    # Add the backend directory to Python path
    backend_dir = Path(__file__).parent
    sys.path.insert(0, str(backend_dir))

    # Check for .env file
    env_file = backend_dir / '.env'
    if not env_file.exists():
        print("⚠️  Warning: .env file not found!")
        print("Please copy .env.example to .env and add your OPENAI_API_KEY")
        print()

    # Import and run the app
    try:
        from app import app
        print("🚀 Starting EduMCP Backend...")
        print("📍 Backend will be available at: http://localhost:5000")
        print("📖 Open frontend/index.html in your browser to start learning!")
        print()
        app.run(host='0.0.0.0', port=5000, debug=True)
    except ImportError as e:
        print(f"❌ Error importing app: {e}")
        print("Make sure you've installed the requirements:")
        print("pip install -r requirements.txt")
    except Exception as e:
        print(f"❌ Error starting server: {e}")

if __name__ == "__main__":
    import os
    port = int(os.environ.get("PORT", 5000))
    app.run(host='0.0.0.0', port=port)
