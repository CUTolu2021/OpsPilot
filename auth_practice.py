import os
from dotenv import load_dotenv
load_dotenv() 

api_token = os.getenv("OPSPILOT_DEMO_TOKEN")
if api_token:
    auth_headers = {
        "Authorization":f"Bearer {api_token}"
    }
    print("API token loaded successfully\nAuthorization header prepared")
else:
    print("API token missing")