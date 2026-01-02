import os
import random
from flask import Flask, request, jsonify
from flask_cors import CORS
app = Flask(__name__)
CORS(app)

# Load data
data = {}
BASE_DIR = os.path.dirname(os.path.abspath(__file__))
DATA_PATH = os.path.join(BASE_DIR, "..", "dataset", "mood_data.txt")

data = {}
with open(DATA_PATH, "r", encoding="utf-8") as f:
    lines = f.readlines()

current_mood = None
for line in lines:
    line = line.strip()
    if line.startswith("[Mood:"):
        current_mood = line.replace("[Mood:", "").replace("]", "").strip()
        data[current_mood] = []
    elif line and current_mood:
        data[current_mood].append(line)

@app.route("/generate", methods=["POST"])
def generate():
    mood = request.json.get("mood")

    if mood in data and data[mood]:
    
        return jsonify({"quote":random.choice(data[mood]) })

    return jsonify({"quote": "No quote found for this mood."})

if __name__ == "__main__":
    app.run(debug=True)