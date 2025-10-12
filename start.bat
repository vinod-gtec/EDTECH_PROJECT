@echo off
echo 🎓 EduMCP AI Tutor - Starting Backend...
echo.

cd backend

if not exist venv (
    echo Creating virtual environment...
    python -m venv venv
)

echo Activating virtual environment...
call venv\Scripts\activate

if not exist .env (
    echo Copying .env.example to .env...
    copy .env.example .env
    echo ⚠️  Please edit .env and add your OPENAI_API_KEY!
    pause
)

echo Installing/updating dependencies...
pip install -r requirements.txt

echo.
echo 🚀 Starting EduMCP Backend...
echo Open frontend/index.html in your browser to start learning!
echo.

python run.py
