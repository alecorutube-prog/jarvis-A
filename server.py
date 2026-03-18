from flask import Flask, request, jsonify
from flask_cors import CORS
from openai import OpenAI
import os

app = Flask(__name__)
CORS(app)

client = OpenAI(api_key=os.environ.get("OPENAI_API_KEY"))

memory_store = {}

@app.route("/")
def home():
    return "Jarvis running"

@app.route("/chat", methods=["POST"])
def chat():
    data = request.json
    msg = data["message"]
    user = data.get("user", "default")

    if user not in memory_store:
        memory_store[user] = []

    memory_store[user].append({"role":"user","content":msg})
    memory_store[user] = memory_store[user][-6:]

    messages = [
        {"role":"system","content":"You are Jarvis, a smart AI assistant."}
    ] + memory_store[user]

    response = client.chat.completions.create(
        model="gpt-4o-mini",
        messages=messages
    )

    reply = response.choices[0].message.content

    memory_store[user].append({"role":"assistant","content":reply})

    return jsonify({"response": reply})

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=10000)
