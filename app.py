from flask import Flask, render_template, request, jsonify, session
import os
import json
from groq import Groq
from dotenv import load_dotenv

load_dotenv()

app = Flask(__name__)
app.secret_key = "college_faq_secret"

client = Groq(api_key=os.getenv("GROQ_API_KEY"))

with open("intent.json", "r") as file:
    data = json.load(file)

intents = data["intents"]

def build_system_prompt(intents):
    prompt = """
You are a helpful college FAQ assistant for ABC Engineering College.
You ONLY answer questions related to college topics listed below.
If a student asks anything outside these topics reply exactly:
'I can only answer college-related questions. Please ask about 
admissions, fees, courses, hostel, exams, library, placements 
or contact info.'
Keep answers short, friendly and helpful.

Knowledge Base:
---
"""
    for intent in intents:
        tag      = intent["tag"]
        response = intent["responses"][0]
        examples = ", ".join(intent["examples"])
        prompt += f"\nTopic: {tag}\n"
        prompt += f"Student may ask: {examples}\n"
        prompt += f"Your answer: {response}\n"
        prompt += "---\n"
    return prompt

SYSTEM_PROMPT = build_system_prompt(intents)

@app.route("/")
def index():
    session["history"] = []
    return render_template("index.html")

@app.route("/chat", methods=["POST"])
def chat():
    user_message = request.json.get("message", "")
    history      = session.get("history", [])

    messages = [{"role": "system", "content": SYSTEM_PROMPT}]

    for h in history:
        messages.append({
            "role": h["role"],
            "content": h["parts"][0]
        })

    messages.append({"role": "user", "content": user_message})

    try:
        response = client.chat.completions.create(
            model="llama-3.3-70b-versatile",
            messages=messages,
            max_tokens=300
        )
        bot_reply = response.choices[0].message.content

    except Exception as e:
        print("ERROR:", str(e))
        bot_reply = "Sorry, I am having trouble connecting. Please try again."

    history.append({"role": "user",      "parts": [user_message]})
    history.append({"role": "assistant", "parts": [bot_reply]})
    session["history"] = history[-20:]

    return jsonify({"reply": bot_reply})

if __name__ == "__main__":
    app.run(debug=True)