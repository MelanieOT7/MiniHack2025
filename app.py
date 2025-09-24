import os
import random
from flask import Flask, render_template, request, jsonify, session
import openai  

app = Flask(__name__)
app.secret_key = os.environ.get("FLASK_SECRET_KEY", "default_secret_key")

client = openai.OpenAI(api_key=os.environ.get("OPENAI_API_KEY"))

@app.before_request
def make_session_permanent():
    session.permanent = True
    if "history" not in session:
        session["history"] = []


@app.route("/")
def index():
    return render_template("index.html", history=session.get("history", []))

@app.route("/generate", methods=["POST"])
def generate():
    name = request.form.get("name", "").strip()
    category = request.form.get("category", "compliment").strip()

    if not name:
        return jsonify({"error": "Please enter your name."}), 400

    prompt_text = (
        f"Give a short, friendly compliment to {name}."
        if category == "compliment"
        else f"Give a short, motivational or encouraging message to {name}."
    )

    try:
        response = client.chat.completions.create(
            model="gpt-3.5-turbo",
            messages=[{"role": "user", "content": prompt_text}],
            max_tokens=60,
            temperature=0.7
        )
        message = response.choices[0].message.content.strip()

    except openai.RateLimitError:
        if category == "compliment":
            DEFAULT_COMPLIMENTS = [
                "You're amazing! Keep shining!",
                "Your smile lights up the room!",
                "You have a heart of gold!",
                "You make the world better just by being in it!",
                "You're a true inspiration to everyone around you!"
            ]
            compliment_message = random.choice(
                DEFAULT_COMPLIMENTS
            )
            message = f"🌹{name}🌸, {compliment_message}😍❤️😘🥰😘!"
        else:
            DEFAULT_MOTIVATIONS = [
                "Keep pushing forward! You’ve got this!",
                "Believe in yourself and all that you are!",
                "Every step you take is a step closer to your dreams!",
                "Never give up – greatness is ahead!",
                "Your potential is limitless. Keep going!"
            ]
            motivation_message = random.choice(
                DEFAULT_MOTIVATIONS
            )
            message = f"🌹{name}🌸,{motivation_message}!👌🙌🔥✨!"

    except openai.OpenAIError as e:
        return jsonify({"error": str(e)}), 500

    session["history"].append({"category": category, "message": message})
    session.modified = True

    return jsonify({"message": message, "history": session["history"]})

if __name__ == "__main__":
    if not os.path.exists("templates"):
        os.makedirs("templates")
    app.run(debug=True)
