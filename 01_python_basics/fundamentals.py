name = "Tchai"
years_experience = 4
is_certified = True

print("Hello, my name is", name)
print("I have", years_experience, "years of experience")
print("Am I certified?", is_certified)

favorite_tool = input("What IAM tool are you most excited ot master? ")
print("Great choice! You'll be a", favorite_tool, "pro in no time.")

iam_tools = ["Okta", "Entra ID", "CyberArk", "Active Directory"]

print("Tools I've worked with:", iam_tools)
print("First tool I learned:", iam_tools[0])
print("Total tools:", len(iam_tools))

for tool in iam_tools:
	print("-", tool)

user = {
	"first_name": "Tchai",
	"last_name": "Chambers",
	"email": "tchaiwanda.chambers@gmail.com",
	"role": "IAM Engineer",
	"active": True
}

print("Full user record:", user)
print("Email:", user["email"])
print("Role:", user["role"])

user["department"] = "Security"
print("Updated user record:", user)

def greet_user(name, role):
	print(f"Welcome, {name}! You're working as a {role}.")
greet_user("Tchai", "IAM Engineer")
greet_user("Alex", "Security Analyst")
