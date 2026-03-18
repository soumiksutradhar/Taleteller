from flask import Flask, request, jsonify, render_template
from groq import Groq
import os

app = Flask(__name__)
client = Groq(api_key=os.environ.get("GROQ_API_KEY"))

@app.route("/")
def home():
    return render_template("index.html")

@app.route("/generate", methods=["POST"])
def generate():
    data = request.json
    topic = data.get("topic", "")
    words = int(data.get("words", 150))

    # Basic safety limits
    if words < 10:
        words = 10
    if words > 600:
        words = 600

    prompt = f"""
Write a coherent fictional short story.
Topic: {topic}
Target length: about {words} words.
Rules:
- Only output the story.
- Do NOT include headings.
- Do NOT include instructions.
- Do NOT include explanations.
- Do NOT include word counts.
"""
    max_tokens = words * 2

    response = client.chat.completions.create(
        model="llama-3.3-70b-versatile",
        messages=[{"role": "user", "content": prompt}],
        max_tokens=max_tokens
    )

    story = response.choices[0].message.content
    return jsonify({"story": story})

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000, debug=True)
