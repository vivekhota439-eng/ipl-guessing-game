from flask import Flask, request, jsonify, render_template
from flask_cors import CORS
import uuid

app = Flask(__name__, template_folder='templates')
CORS(app)

# -----------------------------------------
# HOME ROUTE
# -----------------------------------------
@app.route('/')
def home():
    return render_template('index.html')

# -----------------------------------------
# IPL PLAYERS
# -----------------------------------------
IPL_PLAYERS = [
    {"name": "Virat Kohli", "role": "Batsman", "team": "RCB", "country": "India", "captain": True},
    {"name": "MS Dhoni", "role": "Wicketkeeper-Batsman", "team": "CSK", "country": "India", "captain": True},
    {"name": "Rohit Sharma", "role": "Batsman", "team": "MI", "country": "India", "captain": True},
    {"name": "AB de Villiers", "role": "Batsman", "team": "RCB", "country": "South Africa", "captain": False},
    {"name": "David Warner", "role": "Batsman", "team": "SRH", "country": "Australia", "captain": True},
    {"name": "Jasprit Bumrah", "role": "Bowler", "team": "MI", "country": "India", "captain": False},
    {"name": "Rashid Khan", "role": "Bowler", "team": "GT", "country": "Afghanistan", "captain": False},
    {"name": "Hardik Pandya", "role": "All-rounder", "team": "MI", "country": "India", "captain": True},
    {"name": "Andre Russell", "role": "All-rounder", "team": "KKR", "country": "West Indies", "captain": False},
    {"name": "Chris Gayle", "role": "Batsman", "team": "RCB", "country": "West Indies", "captain": False},
]

# -----------------------------------------
# FIXED QUESTIONS
# -----------------------------------------
QUESTIONS = [
    {
        "question": "Is your player an Indian player?",
        "key": "country",
        "value": "India"
    },
    {
        "question": "Is your player a batsman?",
        "key": "role",
        "value": "Batsman"
    },
    {
        "question": "Is your player a bowler?",
        "key": "role",
        "value": "Bowler"
    },
    {
        "question": "Is your player an all-rounder?",
        "key": "role",
        "value": "All-rounder"
    },
    {
        "question": "Is your player a captain?",
        "key": "captain",
        "value": True
    },
    {
        "question": "Does your player play for RCB?",
        "key": "team",
        "value": "RCB"
    },
    {
        "question": "Does your player play for MI?",
        "key": "team",
        "value": "MI"
    },
    {
        "question": "Is your player a foreign player?",
        "key": "country_not",
        "value": "India"
    }
]

sessions = {}

# -----------------------------------------
# FILTER FUNCTION
# -----------------------------------------
def filter_players(players, answer, qdata):

    if answer not in ["yes", "no"]:
        return players

    key = qdata["key"]
    value = qdata["value"]

    filtered = players

    if key == "country_not":

        if answer == "yes":
            filtered = [p for p in players if p["country"] != value]
        else:
            filtered = [p for p in players if p["country"] == value]

    elif key == "captain":

        if answer == "yes":
            filtered = [p for p in players if p["captain"] == True]
        else:
            filtered = [p for p in players if p["captain"] == False]

    else:

        if answer == "yes":
            filtered = [p for p in players if value in str(p[key])]
        else:
            filtered = [p for p in players if value not in str(p[key])]

    return filtered if filtered else players

# -----------------------------------------
# START GAME
# -----------------------------------------
@app.route('/api/start', methods=['POST'])
def start_game():

    session_id = str(uuid.uuid4())

    sessions[session_id] = {
        "players": IPL_PLAYERS.copy(),
        "question_index": 0
    }

    first_question = QUESTIONS[0]["question"]

    return jsonify({
        "session_id": session_id,
        "question": first_question,
        "total_players": len(IPL_PLAYERS)
    })

# -----------------------------------------
# ANSWER API
# -----------------------------------------
@app.route('/api/answer', methods=['POST'])
def answer_question():

    data = request.json

    session_id = data.get("session_id")
    answer = data.get("answer")

    if session_id not in sessions:
        return jsonify({"error": "Invalid session"}), 400

    session = sessions[session_id]

    q_index = session["question_index"]

    current_question = QUESTIONS[q_index]

    # FILTER PLAYERS
    session["players"] = filter_players(
        session["players"],
        answer,
        current_question
    )

    remaining = session["players"]

    # NEXT QUESTION
    session["question_index"] += 1

    # FINAL GUESS
    if len(remaining) == 1 or session["question_index"] >= len(QUESTIONS):

        guess = remaining[0] if remaining else {
            "name": "Unknown",
            "role": "Unknown",
            "team": "Unknown",
            "country": "Unknown"
        }

        return jsonify({
            "is_final_guess": True,
            "guess": guess,
            "remaining_players": len(remaining),
            "confidence": 95
        })

    next_question = QUESTIONS[session["question_index"]]["question"]

    return jsonify({
        "is_final_guess": False,
        "question": next_question,
        "remaining_players": len(remaining),
        "confidence": int(100 / len(remaining))
    })

# -----------------------------------------
# FEEDBACK
# -----------------------------------------
@app.route('/api/feedback', methods=['POST'])
def feedback():

    return jsonify({
        "message": "Thanks for playing!"
    })

# -----------------------------------------
# RUN APP
# -----------------------------------------
if __name__ == '__main__':
    app.run(debug=True, port=5000)