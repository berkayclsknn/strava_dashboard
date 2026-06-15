import os
from stravalib.client import Client

# 1. PUT YOUR CORE API KEYS HERE
# (Get these from your Strava API settings page online)
CLIENT_ID = '237398' 
CLIENT_SECRET = '558a37e4b80b125a0c6e66d88baf38e734593351'

client = Client()

if CLIENT_ID == 'YOUR_STRAVA_CLIENT_ID_HERE':
    print("❌ ERROR: Please open this script file and replace the placeholder Client ID and Secret with your actual keys first!")
    exit()

# 2. Generate the login link with explicit activity access
url = client.authorization_url(
    client_id=CLIENT_ID,
    redirect_uri='http://localhost',
    scope=['activity:read_all'],
    approval_prompt='force'
)

print("\n====================================================")
print("👉 STEP 1: Copy and paste this exact link into your browser:")
print("====================================================")
print(url)
print("\n👉 STEP 2: Log in, check the box 'View data about your activities', and click Authorize.")
print("👉 STEP 3: Your browser will redirect to a 'broken' localhost page.")

# 3. Interactive prompt pauses right here in your terminal
code = input("\n👉 STEP 4: Look at the URL bar of that broken page. Copy the code after 'code=' and paste it here: ").strip()

if code:
    print("\n====================================================")
    print("🔄 STEP 5: Exchanging your code for real keys...")
    print("====================================================")
    try:
        token_response = client.exchange_code_for_token(
            client_id=CLIENT_ID,
            client_secret=CLIENT_SECRET,
            code=code
        )
        print("\n🎉 IT WORKED! Erase everything inside your current `.env` file and replace it with this:\n")
        print(f"STRAVA_CLIENT_ID={CLIENT_ID}")
        print(f"STRAVA_CLIENT_SECRET={CLIENT_SECRET}")
        print(f"STRAVA_REFRESH_TOKEN={token_response['refresh_token']}")
        print(f"STRAVA_ACCESS_TOKEN={token_response['access_token']}")
        print("\n====================================================")
    except Exception as e:
        print(f"\n❌ Error exchanging token: {e}")