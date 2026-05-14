@echo off
REM IPL Akinator - Quick Start for Windows

echo.
echo ======================================
echo   🏏 IPL Akinator - Quick Start
echo ======================================
echo.

REM Check Python
python --version >nul 2>&1
if errorlevel 1 (
    echo ❌ Python नहीं मिला! Python 3.8+ इंस्टॉल करो
    echo https://www.python.org/downloads/
    pause
    exit /b 1
)

echo ✅ Python installed

REM Install dependencies
echo.
echo 📦 Dependencies इंस्टॉल हो रहे हैं...
pip install -r requirements.txt

if errorlevel 1 (
    echo ❌ Dependencies install नहीं हो सके
    pause
    exit /b 1
)

echo ✅ Dependencies installed

REM Check API Key
echo.
echo 🔑 Gemini API Key डालो:
echo https://makersuite.google.com/app/apikeys
echo.
set /p API_KEY="API Key: "

if "%API_KEY%"=="" (
    echo ❌ API Key blank है!
    pause
    exit /b 1
)

echo ✅ API Key set

REM Create .env file
echo GEMINI_API_KEY=%API_KEY% > .env
echo ✅ .env file created

REM Start Flask
echo.
echo 🚀 Flask Server start हो रहा है...
echo.
echo 👉 Browser में खोलो: http://localhost:5000/index.html
echo.
echo CTRL+C दबाके stop करो
echo.

python app.py
