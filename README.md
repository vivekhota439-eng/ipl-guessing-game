# IPL Guessing Game

An AI-powered IPL player guessing game built using Flask, Gemini AI, HTML, CSS, and JavaScript.

The game asks smart questions and tries to guess the IPL player you are thinking about within 8 questions.

---

# Features

- AI-generated IPL player questions
- Smart player filtering system
- Interactive frontend UI
- Flask backend API
- Gemini AI integration
- Session-based gameplay
- IPL players database
- Real-time question answering

---

# Technologies Used

- Python
- Flask
- HTML
- CSS
- JavaScript
- Google Gemini API

---

# Project Structure

```bash
ipl-guessing-game/
│
├── app.py
├── requirements.txt
├── README.md
│
├── templates/
│   └── index.html
│
└── static/
```

---

# Installation Guide

## 1. Clone Repository

```bash
git clone https://github.com/vivekhota439-eng/ipl-guessing-game.git
```

---

## 2. Open Project Folder

```bash
cd ipl-guessing-game
```

---

## 3. Create Virtual Environment

### Windows

```bash
python -m venv .venv
```

Activate virtual environment:

```bash
.venv\Scripts\activate
```

---

## 4. Install Required Packages

```bash
pip install -r requirements.txt
```

---

# Setup Gemini API Key

Open `app.py`

Find this line:

```python
genai.configure(api_key="YOUR_GEMINI_API_KEY")
```

Replace with your actual Gemini API Key:

```python
genai.configure(api_key="YOUR_REAL_API_KEY")
```

You can get API key from:

https://makersuite.google.com/app/apikey

---

# Run The Project

```bash
python app.py
```

Server will start on:

```bash
http://127.0.0.1:5000
```

Open browser and visit:

```bash
http://127.0.0.1:5000
```

---

# How To Play

1. Open the website
2. Think of any IPL player
3. Click "Start Game"
4. Answer AI questions with:
   - Yes
   - No
   - Maybe
   - Don't Know
5. AI will try to guess your player within 8 questions

---

# Example Questions

```text
Is your player an Indian player?
Is your player a batsman?
Is your player a captain?
Does your player play for RCB?
```

---

# API Endpoints

## Start Game

```http
POST /api/start
```

---

## Submit Answer

```http
POST /api/answer
```

---

## Submit Feedback

```http
POST /api/feedback
```

---

# Requirements

Example `requirements.txt`

```txt
flask
flask-cors
google-generativeai
```

Install using:

```bash
pip install -r requirements.txt
```

---

# Common Errors

## 1. Git Not Recognized

Install Git from:

https://git-scm.com/downloads

Restart VS Code after installation.

---

## 2. Flask Server Not Running

Run:

```bash
python app.py
```

before opening the website.

---

## 3. Gemini API Error

Check:
- API key is correct
- Internet connection is working
- Gemini API is enabled

---

# Future Improvements

- More IPL players
- Better AI filtering
- Player images
- Score system
- Multiplayer mode
- Voice support
- Better question logic

---

# Author

Vivek Hota

GitHub:
https://github.com/vivekhota439-eng

---

# License

This project is open-source and free to use.
