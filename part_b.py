
import secrets
import time

# Identity Provider (IdP)
users = {
    "student": "1234"
}

sessions = {}

def authenticate(username, password):
    if username in users and users[username] == password:
        token = secrets.token_urlsafe(16)
        sessions[token] = {
            "user": username,
            "expires_at": time.time() + 60
        }
        print("Authentication successful!")
        print("Session token created.")
        return token

    print("Authentication failed!")
    return None


# Service Provider 1: Moodle
def access_moodle(token):
    if not token or token not in sessions:
        print("Moodle: Access denied!")
        return

    if time.time() > sessions[token]["expires_at"]:
        print("Moodle: Session expired. Access denied!")
        return

    print("Moodle: Access granted!")


# Service Provider 2: Library Portal
def access_library(token):
    if not token or token not in sessions:
        print("Library: Access denied!")
        return

    if time.time() > sessions[token]["expires_at"]:
        print("Library: Session expired. Access denied!")
        return

    print("Library: Access granted!")


# Main program
print("=== Part B: Local SSO Simulation ===")

token = authenticate("student", "1234")

print("\nAccessing services with one login:")
access_moodle(token)
access_library(token)

print("\nTesting missing token:")
access_moodle(None)

print("\nTesting invalid token:")
access_library("invalid_token")

print("\nTesting expired token:")
expired_token = authenticate("student", "1234")
sessions[expired_token]["expires_at"] = time.time() - 1
access_moodle(expired_token)
