from flask import Flask, jsonify, request

app = Flask(__name__)

# In-memory tally (resets on restart; good for practice)
tally = {"cats": 0, "dogs": 0}

@app.get("/health")
def health():
    return "ok", 200

@app.get("/")
def root():
    return jsonify({"tally": tally}), 200

@app.post("/vote")
def vote():
    data = request.get_json(silent=True) or {}
    choice = data.get("choice")
    if choice not in ("cats", "dogs"):
        return jsonify({"error": "choice must be 'cats' or 'dogs'"}), 400
    tally[choice] += 1
    return jsonify({"tally": tally}), 201

if __name__ == "__main__":
    # Local dev
    app.run(host="0.0.0.0", port=8080)