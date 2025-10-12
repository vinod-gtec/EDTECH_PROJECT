#!/usr/bin/env python3
"""
EduMCP Setup Verification Script
Checks if the system is ready to run EduMCP
"""

import os
import sys
import subprocess
import json
from pathlib import Path

def check_python_version():
    """Check if Python version is adequate"""
    version = sys.version_info
    if version.major >= 3 and version.minor >= 8:
        print(f"✅ Python {version.major}.{version.minor}.{version.micro} - OK")
        return True
    else:
        print(f"❌ Python {version.major}.{version.minor}.{version.micro} - Need Python 3.8+")
        return False

def check_virtual_environment():
    """Check if virtual environment exists"""
    venv_path = Path("backend/venv")
    if venv_path.exists():
        print("✅ Virtual environment - Found")
        return True
    else:
        print("⚠️  Virtual environment - Not found (will be created)")
        return False

def check_env_file():
    """Check if .env file exists and has API key"""
    env_path = Path("backend/.env")
    if env_path.exists():
        try:
            with open(env_path, 'r') as f:
                content = f.read()
                if 'OPENAI_API_KEY=' in content and 'your_api_key_here' not in content:
                    print("✅ Environment file - Configured")
                    return True
                else:
                    print("⚠️  Environment file - Missing API key")
                    return False
        except Exception:
            print("❌ Environment file - Error reading")
            return False
    else:
        print("⚠️  Environment file - Not found")
        return False

def check_dependencies():
    """Check if Python dependencies are installed"""
    try:
        import flask
        import requests
        import openai
        print("✅ Python dependencies - Installed")
        return True
    except ImportError as e:
        print(f"⚠️  Python dependencies - Missing: {e}")
        return False

def check_directory_structure():
    """Check if all required directories and files exist"""
    required_files = [
        "backend/app.py",
        "backend/requirements.txt",
        "backend/agents/tutor_agent.py",
        "backend/mcp_resources/schema.json",
        "backend/mcp_resources/tools/content_fetcher.py",
        "backend/database/student_data.json",
        "frontend/index.html",
        "frontend/app.js",
        "frontend/style.css"
    ]

    missing_files = []
    for file_path in required_files:
        if not Path(file_path).exists():
            missing_files.append(file_path)

    if not missing_files:
        print("✅ Project structure - Complete")
        return True
    else:
        print(f"❌ Project structure - Missing files: {missing_files}")
        return False

def check_internet_connection():
    """Check internet connectivity for APIs"""
    try:
        import urllib.request
        urllib.request.urlopen('https://en.wikipedia.org', timeout=5)
        print("✅ Internet connection - OK")
        return True
    except:
        print("❌ Internet connection - Failed")
        return False

def main():
    print("🔍 EduMCP Setup Verification")
    print("=" * 40)

    checks = [
        ("Python Version", check_python_version),
        ("Virtual Environment", check_virtual_environment),
        ("Environment File", check_env_file),
        ("Project Structure", check_directory_structure),
        ("Python Dependencies", check_dependencies),
        ("Internet Connection", check_internet_connection)
    ]

    results = {}
    for name, check_func in checks:
        results[name] = check_func()

    print()
    print("=" * 40)
    print("📊 SUMMARY")
    print("=" * 40)

    passed = sum(results.values())
    total = len(results)

    for name, result in results.items():
        status = "✅ PASS" if result else "❌ FAIL"
        print(f"{name:<20} {status}")

    print()
    print(f"Overall: {passed}/{total} checks passed")

    if passed == total:
        print("🎉 Your EduMCP setup is ready!")
        print("Run 'python backend/run.py' to start the backend")
        print("Then open 'frontend/index.html' in your browser")
    else:
        print("⚠️  Please fix the issues above before running EduMCP")

        if not results["Environment File"]:
            print()
            print("💡 To fix environment file:")
            print("   1. Copy backend/.env.example to backend/.env")
            print("   2. Edit backend/.env and add your OpenAI API key")

        if not results["Python Dependencies"]:
            print()
            print("💡 To install dependencies:")
            print("   1. cd backend")
            print("   2. python -m venv venv")
            print("   3. source venv/bin/activate (or venv\Scripts\activate on Windows)")
            print("   4. pip install -r requirements.txt")

if __name__ == "__main__":
    main()
