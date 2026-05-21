from flask import Flask, render_template, request
import sqlite3
import nltk
from nltk.chat.util import Chat, reflections

nltk.download('punkt')

app = Flask(__name__)

# Chat patterns and responses
pairs = [
    [
        r"hi|hello|hey",
        ["Hello!", "Hi there!", "Hey! How can I help you?"]
    ],
    [
        r"what is your name ?",
        ["I am an AI Chatbot created using Python."]
    ],
    [
        r"how are you ?",
        ["I'm doing great! How about you?"]
    ],
    [
        r"(.*) your creator ?",
        ["I was created by a Python developer."]
    ],
    [
        r"bye",
        ["Goodbye!", "See you later!"]
    ],
    [
        r"(.*)",
        ["Sorry, I didn't understand that."]
    ]
]

chatbot = Chat(pairs, reflections)

# Create database
def init_db():
    conn = sqlite3.connect('chatbot.db')
    cursor = conn.cursor()

    cursor.execute('''
        CREATE TABLE IF NOT EXISTS chats (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            user_message TEXT,
            bot_response TEXT
        )
    ''')

    conn.commit()
    conn.close()

init_db()

@app.route("/", methods=["GET", "POST"])
def home():
    response = ""

    if request.method == "POST":
        user_message = request.form["message"]

        response = chatbot.respond(user_message)

        # Save chat in database
        conn = sqlite3.connect('chatbot.db')
        cursor = conn.cursor()

        cursor.execute(
            "INSERT INTO chats (user_message, bot_response) VALUES (?, ?)",
            (user_message, response)
        )

        conn.commit()
        conn.close()

    return render_template("index.html", response=response)

if __name__ == "__main__":
    app.run(debug=True)