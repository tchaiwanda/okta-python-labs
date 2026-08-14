import requests

# A free public API for practice - returns fake "user" data

response = requests.get("https://jsonplaceholder.typicode.com/users/1")

print("Status code:", response.status_code)
print("Raw JSON:", response.json())

user = response.json()
print("\nName:", user["name"])
print("Email:", user["email"])

#Deliberately hitting a URL that doesn't exist to see a failure response
bad_response = requests.get("https://jsonplaceholder.typicode.com/users/99999")

print("\n--- Testing a bad request ---")
print("Status code:", bad_response.status_code)

if bad_response.status_code == 200:
	print("Success:", bad_response.json())
else:
	print("Request failed. Status code was not 200.")

#Now let's see what happens with a URL that doesn't exist at all
try:
	broken_response = requests.get("https://this-domain-does-not-exist-12345.com")
	print(broken_response.status_code)
except requests.exceptions.ConnectionError as e:
	print("\nConnection failed! This is a ConnectionError, not a status code issue.")
	print("Python couldn't even reach the server.")
