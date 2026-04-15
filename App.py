from flask import Flask, request, jsonify

app = Flask(__name__)

@app.route("/jarvis", methods=["POST"])
def jarvis():
    data = request.json
    user_input = data.get("message")

    # Simulation OpenClaw logique
    if "youtube" in user_input.lower():
        return jsonify({
            "action": "open_app",
            "target": "youtube",
            "response": "J'ouvre YouTube"
        })

    elif "heure" in user_input.lower():
        return jsonify({
            "action": "time",
            "response": "Je te donne l'heure"
        })

    else:
        return jsonify({
            "action": "none",
            "response": "Je réfléchis encore..."
        })

app.run(host="0.0.0.0", port=10000)
