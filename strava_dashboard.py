import os
from stravalib.client import Client
from dotenv import load_dotenv

load_dotenv()

# Securely fetch all credentials
CLIENT_ID = os.getenv('STRAVA_CLIENT_ID')
CLIENT_SECRET = os.getenv('STRAVA_CLIENT_SECRET')
ACCESS_TOKEN = os.getenv('STRAVA_ACCESS_TOKEN')
REFRESH_TOKEN = os.getenv('STRAVA_REFRESH_TOKEN') # Add this line

client = Client()

# This is the "Smart" way to login:
client.access_token = ACCESS_TOKEN
client.refresh_token = REFRESH_TOKEN
client.client_id = CLIENT_ID
client.client_secret = CLIENT_SECRET

# Now, if you run this, the warning should disappear
athlete = client.get_athlete()
print(f"Logged in as: {athlete.firstname} {athlete.lastname}")

# Let's test pulling some data!
activities = client.get_activities(limit=5)
print("\nYour last 5 activities:")
for activity in activities:
    print(f"- {activity.name} ({activity.type}): {activity.distance}")