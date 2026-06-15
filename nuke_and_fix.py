import os
from stravalib.client import Client

# 1. Fill these in with your actual Strava settings
CLIENT_ID = '237398'
CLIENT_SECRET = '558a37e4b80b125a0c6e66d88baf38e734593351' 

client = Client()

# Generate the explicit permission URL
url = client.authorization_url(
    client_id=CLIENT_ID,
    redirect_uri='http://localhost',
    scope=['activity:read_all'],
    approval_prompt='force'
)

print("\n1. Copy and paste this link into your browser:")
print(url)

# The script pauses here waiting for your code
code = input("\n2. Authorize, then copy the code from the URL bar and paste it here: ").strip()

if code:
    try:
        # Exchange the temporary code for high-permission tokens
        token_response = client.exchange_code_for_token(
            client_id=CLIENT_ID,
            client_secret=CLIENT_SECRET,
            code=code
        )
        
        # AUTOMATICALLY write perfectly formatted keys to your .env file
        with open('.env', 'w') as f:
            f.write(f"STRAVA_CLIENT_ID={CLIENT_ID}\n")
            f.write(f"STRAVA_CLIENT_SECRET={CLIENT_SECRET}\n")
            f.write(f"STRAVA_REFRESH_TOKEN={token_response['refresh_token']}\n")
            f.write(f"STRAVA_ACCESS_TOKEN={token_response['access_token']}\n")
            
        print("\n🎉 SUCCESS! Your .env file has been programmatically updated with the correct tokens.")
    except Exception as e:
        print(f"\n❌ Error: {e}")