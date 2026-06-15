# Run this quickly in a python terminal or add it to a temporary script
from stravalib.client import Client
import os
from dotenv import load_dotenv

load_dotenv(override=True)
client = Client()

# Paste the fresh code from your incognito browser window here
NEW_CODE = '548c12901ecf6c7176a966802c23d053d8f1ceb5'

token_response = client.exchange_code_for_token(
    client_id=os.getenv('STRAVA_CLIENT_ID'),
    client_secret=os.getenv('STRAVA_CLIENT_SECRET'),
    code=NEW_CODE
)

print(f"NEW REFRESH TOKEN: {token_response['refresh_token']}")
print(f"NEW ACCESS TOKEN: {token_response['access_token']}")