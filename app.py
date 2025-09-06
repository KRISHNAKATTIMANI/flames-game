from flask import Flask, render_template, request, jsonify
import re
from collections import Counter

app = Flask(__name__)

RELATIONS = {
    'F': 'Friends',
    'L': 'Love',
    'A': 'Affection',
    'M': 'Marriage',
    'E': 'Enemies',
    'S': 'Siblings'
}

def sanitize(name: str) -> str:
    """Keep only letters, lowercase them."""
    return re.sub(r'[^a-z]', '', name.lower())

def flames_result(name1: str, name2: str):
    a = sanitize(name1)
    b = sanitize(name2)

    if not a or not b:
        return {"status": "error", "message": "Please enter two valid names (letters/spaces only)."}

    ca = Counter(a)
    cb = Counter(b)

    # Remove common letters
    for ch in set(ca.keys()) | set(cb.keys()):
        common = min(ca.get(ch, 0), cb.get(ch, 0))
        if common:
            ca[ch] -= common
            cb[ch] -= common

    remaining = sum(ca.values()) + sum(cb.values())
    if remaining == 0:
        remaining = 1  # avoid division by zero

    letters = list("FLAMES")
    idx = 0
    while len(letters) > 1:
        idx = (idx + remaining - 1) % len(letters)
        letters.pop(idx)

    letter = letters[0]
    return {
        "status": "ok",
        "count": remaining,
        "letter": letter,
        "relation": RELATIONS[letter]
    }

@app.route("/")
def index():
    return render_template("index.html")

@app.route("/api/flames", methods=["POST"])
def api_flames():
    data = request.get_json(silent=True) or {}
    name1 = data.get("name1", "")
    name2 = data.get("name2", "")
    result = flames_result(name1, name2)
    code = 200 if result.get("status") == "ok" else 400
    return jsonify(result), code

if __name__ == "__main__":
    app.run(debug=True)
