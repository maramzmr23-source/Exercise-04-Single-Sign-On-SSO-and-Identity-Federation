
import time

# Trusted Identity Providers
trusted_issuers = ["University A"]

# Service Provider at University B
SERVICE_AUDIENCE = "University B Library"


# Verify identity assertion
def verify_assertion(assertion):

    if assertion["issuer"] not in trusted_issuers:
        print("Access denied: Unknown issuer!")
        return

    if assertion["audience"] != SERVICE_AUDIENCE:
        print("Access denied: Incorrect audience!")
        return

    if time.time() > assertion["expiration"]:
        print("Access denied: Assertion expired!")
        return

    print("Access granted!")
    print("Welcome:", assertion["user_id"])


# Valid identity assertion
valid_assertion = {
    "user_id": "student123",
    "issuer": "University A",
    "audience": "University B Library",
    "expiration": time.time() + 60
}

print("=== Valid Assertion ===")
verify_assertion(valid_assertion)


# Unknown issuer
unknown_issuer = valid_assertion.copy()
unknown_issuer["issuer"] = "Unknown University"

print("\n=== Unknown Issuer ===")
verify_assertion(unknown_issuer)


# Incorrect audience
incorrect_audience = valid_assertion.copy()
incorrect_audience["audience"] = "University B Moodle"

print("\n=== Incorrect Audience ===")
verify_assertion(incorrect_audience)


# Expired assertion
expired_assertion = valid_assertion.copy()
expired_assertion["expiration"] = time.time() - 1

print("\n=== Expired Assertion ===")
verify_assertion(expired_assertion)
