@echo off
echo Starting Finance AI App - Integrated Full-Stack Application
echo.

echo Checking if Docker is available...
docker --version >nul 2>&1
if %errorlevel% neq 0 (
    echo Docker not found. Starting with local development...
    echo.
    echo Starting Backend...
    start "Backend" cmd /k "cd backend && python app.py"
    
    echo.
    echo Backend started at http://localhost:5000
    echo Web frontend available at http://localhost:5000
    echo.
    echo To start mobile app:
    echo 1. cd frontend/mobile
    echo 2. npm install
    echo 3. npm start
    echo.
    pause
) else (
    echo Docker found. Starting with Docker Compose...
    echo.
    docker-compose up --build
)

pause
