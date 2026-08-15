import os
import csv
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

def create_user(first_name, last_name, email):
	payload = {
		"profile": {
			"firstName": first_name,
			"lastName": last_name,
			"email": email,
			"login": email
		}
	}
	response = requests.post(
		f"{org_url}/api/v1/users?activate=false",
		headers=headers,
		json=payload
	)
	return response
with open("test_users.csv", "r") as file:
	reader = csv.DictReader(file)
	for row in reader:
		response = create_user(row["firstName"], row["lastName"], row["email"])
		if response.status_code == 200:
			print(f"Created: {row['firstName']} {row['lastName']} ({row['email']})")
		else:
			print(f"Failed: {row['email']} - Status {response.status_code}: {response.json()}")
