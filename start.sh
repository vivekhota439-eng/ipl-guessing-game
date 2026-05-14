#!/bin/bash

# IPL Akinator - Quick Start for Mac/Linux

echo ""
echo "======================================"
echo "  🏏 IPL Akinator - Quick Start"
echo "======================================"
echo ""

# Check Python
if ! command -v python3 &> /dev/null; then
    echo "❌ Python नहीं मिला! Python 3.8+ इंस्टॉल करो"
    echo "https://www.python.org/downloads/"
    exit 1
fi

echo "✅ Python installed: $(python3 --version)"

# Install dependencies
echo ""
echo "📦 Dependencies इंस्टॉल हो रहे हैं..."
pip3 install -r requirements.txt

if [ $? -ne 0 ]; then
    echo "❌ Dependencies install नहीं हो सके"
    exit 1
fi

echo "✅ Dependencies installed"

# Check API Key
echo ""
echo "🔑 Gemini API Key डालो:"
echo "https://makersuite.google.com/app/apikeys"
echo ""
read -p "API Key: " API_KEY

if [ -z "$API_KEY" ]; then
    echo "❌ API Key blank है!"
    exit 1
fi

echo "✅ API Key set"

# Create .env file
echo "GEMINI_API_KEY=$API_KEY" > .env
echo "✅ .env file created"

# Start Flask
echo ""
echo "🚀 Flask Server start हो रहा है..."
echo ""
echo "👉 Browser में खोलो: http://localhost:5000/index.html"
echo ""
echo "CTRL+C दबाके stop करो"
echo ""

python3 app.py
