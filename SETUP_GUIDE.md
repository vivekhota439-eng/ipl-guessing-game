# 🏏 IPL Akinator - Installation & Setup Guide

## 📋 Requirements

- Python 3.8+
- Google Gemini API Key (FREE!)
- Flask
- Basic terminal knowledge

---

## ⚙️ Step-by-Step Setup

### Step 1: Google Gemini API Key खरीदो (FREE)

1. जाओ: https://makersuite.google.com/app/apikeys
2. "Create API Key" पर क्लिक करो
3. API Key कॉपी करो (यह SECRET है!)

### Step 2: Files सेटअप करो

अपने कंप्यूटर पर एक नया फ़ोल्डर बनाओ:
```bash
mkdir ipl-akinator
cd ipl-akinator
```

इन files को यहाँ डालो:
- `app.py` (Flask Backend)
- `index.html` (Frontend)
- `requirements.txt` (Dependencies)

### Step 3: Python Dependencies इंस्टॉल करो

```bash
pip install -r requirements.txt
```

### Step 4: Environment Variables सेटअप करो

`.env` नाम की नई file बनाओ:

**Windows:**
```
set GEMINI_API_KEY=YOUR_API_KEY_HERE
python app.py
```

**Mac/Linux:**
```bash
export GEMINI_API_KEY=YOUR_API_KEY_HERE
python app.py
```

या सीधे `app.py` में Replace करो:
```python
genai.configure(api_key="YOUR_API_KEY_HERE")
```

### Step 5: Server चलाओ

```bash
python app.py
```

आपको यह दिखना चाहिए:
```
 * Running on http://127.0.0.1:5000
 * Press CTRL+C to quit
```

### Step 6: Browser में खेलो

`index.html` को Chrome/Firefox में खोलो या:
```
http://localhost:5000
```

---

## 🎮 कैसे खेलते हैं?

1. **खेल शुरू करो** → "खेल शुरू करो" बटन दबाओ
2. **एक IPL खिलाड़ी सोचो** (अपने दिमाग में!)
3. **सवालों का जवाब दो** → Yes/No/Maybe/Don't Know
4. **AI अनुमान लगाएगा** → 8 सवालों में या confidence >= 80% पर
5. **फीडबैक दो** → सही/गलत बताओ

---

## 🔧 Code की समझ

### Backend (`app.py`):
- **IPL_PLAYERS**: सब खिलाड़ियों की list (आप और add कर सकते हैं)
- **generate_next_question()**: Gemini से सवाल generate करता है
- **update_candidates()**: खिलाड़ियों को filter करता है
- **/api/start**: नया game शुरू करता है
- **/api/answer**: user का जवाब process करता है

### Frontend (`index.html`):
- Beautiful Cricket-themed UI
- Real-time progress bar
- Conversation history
- Responsive design

---

## 🚀 Advanced Features (Optional)

### 1. और खिलाड़ी Add करो

`IPL_PLAYERS` list में नए खिलाड़ी add करो:
```python
{
    "name": "Jasprit Bumrah",
    "role": "Bowler",
    "team": "MI",
    "country": "India",
    "captain": False,
    "style": "Fast",
    "position": "Death Bowler"
}
```

### 2. Database Use करो

SQLite/PostgreSQL integrate करो:
```python
import sqlite3
conn = sqlite3.connect('ipl_players.db')
cursor = conn.cursor()
cursor.execute("SELECT * FROM players")
```

### 3. Learning System Improve करो

Feedback को save करो और improve करो:
```python
def learn_from_feedback(session_data):
    # Store failed guesses
    # Retrain question generation
    pass
```

### 4. Live Data Add करो

Cricket API से live stats लाओ:
```python
# Use cricketapi.com या cricapi.com
import requests
response = requests.get("https://cricapi.com/v1/currentMatches")
```

---

## 🐛 Troubleshooting

### Problem: "Cannot connect to localhost:5000"
**Solution:**
```bash
# Check if Flask is running
# Try different port:
python app.py --port 8000
```

### Problem: "GEMINI_API_KEY not found"
**Solution:**
```python
# Directly add in app.py:
genai.configure(api_key="sk-YOUR_KEY")
```

### Problem: "CORS error in browser"
**Solution:**
Already handled in code:
```python
from flask_cors import CORS
CORS(app)
```

### Problem: "Module not found"
**Solution:**
```bash
pip install -r requirements.txt
# या individually:
pip install flask flask-cors google-generativeai
```

---

## 📊 उदाहरण Game Flow

```
User सोचता है: Virat Kohli

Q1: क्या तुम्हारा खिलाड़ी बल्लेबाज़ है?
User: हाँ ✅

Q2: क्या वो aggressive style का बल्लेबाज़ है?
User: हाँ ✅

Q3: क्या वो RCB का है?
User: हाँ ✅

Q4: क्या वो captain रहा है?
User: हाँ ✅

AI: "90% confident! यह Virat Kohli है! 🎯"
User: ✅ सही!
```

---

## 📝 API Endpoints

```
POST /api/start
Request: {}
Response: { session_id, message, question, total_players }

POST /api/answer
Request: { session_id, answer }
Response: { question, remaining_players, confidence, questions_asked }

POST /api/feedback
Request: { session_id, feedback, actual_player }
Response: { message }

GET /api/stats
Response: { total_sessions, active_sessions, total_ipl_players }
```

---

## 🎨 UI Customization

अगर colors change करना है, `index.html` में यह change करो:

```css
:root {
    --primary: #ff6b35;        /* Orange */
    --secondary: #004e89;      /* Blue */
    --accent: #f7b801;         /* Yellow */
}
```

---

## 🚢 Deployment (Optional)

### Heroku पर deploy करो:

1. **Heroku account बनाओ**: heroku.com
2. **Procfile बनाओ**:
   ```
   web: python app.py
   ```
3. **Deploy करो**:
   ```bash
   git init
   git add .
   git commit -m "Initial commit"
   heroku create your-app-name
   git push heroku main
   ```

### Google Cloud Run:

```bash
gcloud run deploy ipl-akinator --source .
```

---

## 🎓 सीखने के लिए Resources

- Flask: https://flask.palletsprojects.com/
- Gemini API: https://makersuite.google.com/
- Cricket Stats: https://cricapi.com/
- Deployment: https://www.heroku.com/

---

## 💡 Next Steps

1. ✅ Code run करो
2. ✅ खेलो और enjoy करो
3. ✅ और खिलाड़ी add करो
4. ✅ Questions को improve करो
5. ✅ Database integrate करो
6. ✅ Deploy करो!

---

## 📞 Support

कोई issue हो तो:
1. Logs check करो (console में)
2. API key verify करो
3. Network check करो (internet working है?)
4. Flask server restart करो

---

**Happy Gaming! 🏏🎮**

"Go out there and guess the IPL legend!"
