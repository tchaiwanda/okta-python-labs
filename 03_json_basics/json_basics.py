import json
# Thia is what a real Okta API response looks like (simplified)
okta_user_response = '''
{
	"id": "00u1a2b3c4d5e6f7g8h9",
	"status": "ACTIVE",
	"profile": {
	"firstName": "Tchai",
	"lastName": "Chambers",
	"email": "tchaiwanda.chambers@gmail.com",
	"login": "tchaiwanda.chambers@gmail.com"
	}
}
'''

# Convert JSON text into a Python dictionary
user_data = json.loads(okta_user_response)

print("User status:", user_data["status"])
print("First name:", user_data["profile"]["firstName"])
print("Email:", user_data["profile"]["email"])

new_user_request = {
	"profile": {
		"firstName": "Alex",
		"lastName": "Rivera",
		"email": "alex.rivera@example.com",
		"login": "alex.rivera@example.com",
	}
}

json_output = json.dumps(new_user_request, indent=2)
print("\nJSON to send to Okta:")
print(json_output)
