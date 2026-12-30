from analyzer import analyze_event

events = [
    ("RECONNAISSANCE", "System information request"),
    ("LOGIN_ATTEMPT", "Multiple failed login attempts"),
    ("COMMAND_EXECUTION", "Suspicious shell command"),
    ("UNKNOWN_ACTIVITY", "Unusual network activity")
]

for event_type, description in events:

    result = analyze_event(event_type, description)

    print("\nEvent:", event_type)
    print("Threat Level:", result["threat_level"])
    print("Risk Score:", result["risk_score"])
    print("Analysis:", result["analysis"])