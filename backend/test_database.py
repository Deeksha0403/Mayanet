
from database import initialize_database, insert_event, get_all_events

# Step 1: Initialize database
initialize_database()
print("Database initialized successfully!")

# Step 2: Insert a test event
event_id = insert_event(
    "192.168.1.105",
    "RECONNAISSANCE",
    "Simulated system information request"
)

print("Event inserted successfully!")
print("Event ID:", event_id)

# Step 3: Retrieve events
events = get_all_events()

print("\nRecorded Events:")

for event in events:
    print(event)
