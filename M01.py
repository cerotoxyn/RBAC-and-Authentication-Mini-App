users = {
    "alice": "admin",
    "bob": "user"
}


def login(username):
    if username in users:
        return {"username": username, "role": users[username]}
    return None


def admin_action(user):
    if user["role"] == "admin":
        print("Admin action allowed")
    else:
        print("Access denied")


def user_action(user):
    if user["role"] == "user":
        print("User action allowed")
    else:
        print("Access denied")


current_user = login("alice")

if current_user:
    print("Logged in as", current_user["username"])
    admin_action(current_user)
    user_action(current_user)

    # My code connects to the CIA triad by showing confidentiality. 
    # Confidentiality means making sure information or actions are only available to authorized users. 
    # In the script, access is restricted based on role, so only the correct user can access certain parts of the program.