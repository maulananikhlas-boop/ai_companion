from flask import Flask, request, jsonify
from openai import OpenAI
from dotenv import load_dotenv
import os

load_dotenv()

app = Flask(__name__)

client = OpenAI(
    api_key=os.getenv("GROQ_API_KEY"),
    base_url="https://api.groq.com/openai/v1"
)

history = [
{
"role":"system",
"content":"Kamu AI companion yang ramah untuk ngobrol dan membantu troubleshooting."
}
]


@app.route("/")
def home():
    return "AI Companion Online"


@app.route("/chat", methods=["POST"])
def chat():

    data = request.get_json()

    user_message = data["message"]

    history.append({
        "role":"user",
        "content":user_message
    })

    response = client.chat.completions.create(
        model="llama-3.3-70b-versatile",
        messages=history
    )

    reply = response.choices[0].message.content

    history.append({
        "role":"assistant",
        "content":reply
    })

    return jsonify({
        "reply": reply
    })


if __name__ == "__main__":
    app.run(debug=True)