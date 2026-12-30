
from database import get_all_events
from analyzer import analyze_event


def get_attacker_profile(source_ip):

    all_events = get_all_events()

    attacker_events = [
        event for event in all_events
        if event["source_ip"] == source_ip
    ]

    total_events = len(attacker_events)

    # Calculate cumulative risk score
    risk_score = 0

    for event in attacker_events:
        analysis = analyze_event(
            event["event_type"],
            event["description"]
        )

        risk_score += analysis["risk_score"]

    # Cap risk score at 100
    risk_score = min(risk_score, 100)

    # Determine overall threat level
    if risk_score >= 60:
        threat_level = "HIGH"
    elif risk_score >= 30:
        threat_level = "MEDIUM"
    else:
        threat_level = "LOW"

    # Count event types
    event_types = {}

    for event in attacker_events:
        event_type = event["event_type"]

        if event_type in event_types:
            event_types[event_type] += 1
        else:
            event_types[event_type] = 1

    return {
        "source_ip": source_ip,
        "total_events": total_events,
        "event_types": event_types,
        "risk_score": risk_score,
        "threat_level": threat_level
    }
