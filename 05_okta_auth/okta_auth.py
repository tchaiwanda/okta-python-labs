import os
import requests
from dotenv import load_dotenv, find_dotenv

# Load variables from .env into the environment
load_dotenv(find_dotenv())

org_url = os.getenv("OKTA_ORG_URL")
api_token = os.getenv("OKTA_API_TOKEN")

headers = {
	"Authorization": f"SSWS {api_token}",
	"Accept": "application/json",
	"Content-Type": "application/json"
}

response = requests.get(f"{org_url}/api/v1/users/me", headers=headers)

print("Status code:", response.status_code)

if response.status_code == 200:
	me = response.json()
	print("Authenticated as:", me["profile"]["login"])
else:
	print("Authentication failed:", respinse.json())

