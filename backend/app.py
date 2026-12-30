
from flask import Flask, request, jsonify
from analyzer import analyze_event
from profiler import get_attacker_profile

from database import (
    initialize_database,
    insert_event,
    get_all_events
)

app = Flask(__name__)

initialize_database()


@app.route("/", methods=["GET"])
def home():
    return jsonify({
        "project": "MAYANET",
        "message": "Cyber Deception and Threat Intelligence System",
        "status": "Running"
    })


@app.route("/api/events", methods=["POST"])
def create_event():

    data = request.get_json(silent=True)

    if not isinstance(data, dict):
        return jsonify({"error": "JSON object required"}), 400

    source_ip = data.get("source_ip")
    event_type = data.get("event_type")
    description = data.get("description", "")

    if not isinstance(source_ip, str) or not source_ip.strip():
        return jsonify({"error": "source_ip is required"}), 400

    if not isinstance(event_type, str) or not event_type.strip():
        return jsonify({"error": "event_type is required"}), 400

    if not isinstance(description, str):
        return jsonify({"error": "description must be text"}), 400

    if len(source_ip) > 45 or len(event_type) > 50 or len(description) > 500:
        return jsonify({"error": "Input is too long"}), 400

    analysis = analyze_event(event_type, description)
    event_id = insert_event(
        source_ip.strip(),
        event_type.strip(),
        description.strip()
    )

    return jsonify({
        "message": "Event recorded successfully",
        "event_id": event_id,
        "analysis": analysis
    }), 201


@app.route("/api/events", methods=["GET"])
def list_events():

    events = get_all_events()

    return jsonify({
        "total_events": len(events),
        "events": events
    })

@app.route("/api/profile/<source_ip>", methods=["GET"])
def attacker_profile(source_ip):

    profile = get_attacker_profile(source_ip)

    return jsonify(profile)

if __name__ == "__main__":
    app.run(host="127.0.0.1", port=5000, debug=False)
