import os
import requests
from dotenv import load_dotenv, find_dotenv

load_dotenv(find_dotenv())

org_url = os.getenv("OKTA_ORG_URL")
api_token = os.getenv("OKTA_API_TOKEN")

headers = {
	"Authorization": f"SSWS {api_token}",
	"Accept": "application/json",
	"Content-Type": "application/json"
}

response = requests.get(f"{org_url}/api/v1/users", headers=headers)

if response.status_code == 200:
	users = response.json()
	print(f"Total users found: {len(users)}\n")
	for user in users:
		first = user["profile"]["firstName"]
		last = user["profile"]["lastName"]
		email = user["profile"]["email"]
		status = user["status"]
		print(f"{first} {last} - {email} - Status; {status}")
else:
	print("Failed to fetch users:", response.status_code, response.json())

print("\n--- Search for a specific user ---")
search_email = input("Enter an email to look up:")

search_responses = requests.get(
	f"{org_url}/api/v1/users/{search_email}",
	headers=headers
)

if search_responses.status_code == 200:
	found_user = search_responses.json()
	print(f"\nFound: {found_user['profile']['firstName']} {found_user['profile']['lastName']}")
	print(f"Status: {found_user['status']}")
	print(f"User ID: {found_user['id']}")
else:
	print(f"\nNo user found for '{search_email}' - Status {search_responses.status_code}")
