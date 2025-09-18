@echo off
echo Setting up Finance AI App for GitHub...

echo.
echo Step 1: Initializing Git repository...
git init

echo.
echo Step 2: Adding all files to git...
git add .

echo.
echo Step 3: Creating initial commit...
git commit -m "Initial commit: Finance AI App with Flask backend and ML features"

echo.
echo Step 4: Checking git status...
git status

echo.
echo ========================================
echo Git repository initialized successfully!
echo.
echo Next steps:
echo 1. Create a new repository on GitHub
echo 2. Copy the repository URL
echo 3. Run these commands:
echo    git remote add origin YOUR_GITHUB_URL
echo    git push -u origin main
echo.
echo See GITHUB_SETUP.md for detailed instructions.
echo ========================================
pause
