# GitHub Setup Guide

This guide will help you add your Finance AI App to GitHub.

## Prerequisites

1. **Install Git** (if not already installed):
   - Download from: https://git-scm.com/download/win
   - Or install via Chocolatey: `choco install git`
   - Or install via winget: `winget install Git.Git`

2. **Create a GitHub account** (if you don't have one):
   - Go to: https://github.com
   - Sign up for a free account

## Step-by-Step Setup

### 1. Initialize Git Repository

Open PowerShell/Command Prompt in your project directory and run:

```bash
# Navigate to your project directory
cd C:\finance_ai_app

# Initialize git repository
git init

# Configure git (replace with your details)
git config user.name "Your Name"
git config user.email "your.email@example.com"
```

### 2. Add Files to Git

```bash
# Add all files to staging
git add .

# Check what will be committed
git status

# Create initial commit
git commit -m "Initial commit: Finance AI App with Flask backend and ML features"
```

### 3. Create GitHub Repository

1. Go to https://github.com
2. Click "New repository" (green button)
3. Repository name: `finance-ai-app` (or your preferred name)
4. Description: "AI-Enhanced Personal Finance Tracker with Flask backend and ML features"
5. Set to Public or Private (your choice)
6. **DO NOT** initialize with README, .gitignore, or license (we already have these)
7. Click "Create repository"

### 4. Connect Local Repository to GitHub

After creating the repository, GitHub will show you commands. Use these:

```bash
# Add GitHub repository as remote origin
git remote add origin https://github.com/YOUR_USERNAME/finance-ai-app.git

# Push your code to GitHub
git push -u origin main
```

### 5. Verify Upload

1. Go to your GitHub repository page
2. You should see all your files uploaded
3. The README.md will display as the repository description

## Project Structure Overview

Your repository contains:

- **Backend**: Flask API with ML models (Prophet, Isolation Forest)
- **Frontend**: Web (React) and Mobile (React Native) applications
- **Features**: 
  - User authentication (JWT)
  - Transaction management
  - Expense forecasting
  - Anomaly detection
  - Financial recommendations
- **Documentation**: Comprehensive README and API docs

## Next Steps

1. **Set up environment variables**:
   - Copy `.env.example` to `.env`
   - Update with your actual values

2. **Deploy to cloud** (optional):
   - Heroku (using Procfile)
   - Railway
   - Render
   - AWS/GCP/Azure

3. **Set up CI/CD** (optional):
   - GitHub Actions for automated testing
   - Automated deployment

## Troubleshooting

- If you get authentication errors, you may need to set up a Personal Access Token
- If files are too large, check .gitignore is working properly
- If you have merge conflicts, resolve them before pushing

## Commands Reference

```bash
# Check status
git status

# Add specific files
git add filename.py

# Commit changes
git commit -m "Your commit message"

# Push to GitHub
git push

# Pull latest changes
git pull

# Check remote repositories
git remote -v
```
