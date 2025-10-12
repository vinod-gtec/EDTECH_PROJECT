#!/bin/bash

echo "🎓 EduMCP AI Tutor - Starting Backend..."
echo

cd backend

if [ ! -d "venv" ]; then
    echo "Creating virtual environment..."
    python3 -m venv venv
fi

echo "Activating virtual environment..."
source venv/bin/activate

if [ ! -f ".env" ]; then
    echo "Copying .env.example to .env..."
    cp .env.example .env
    echo "⚠️  Please edit .env and add your OPENAI_API_KEY!"
    read -p "Press enter to continue..."
fi

echo "Installing/updating dependencies..."
pip install -r requirements.txt

echo
echo "🚀 Starting EduMCP Backend..."
echo "Open frontend/index.html in your browser to start learning!"
echo

python run.py
