import os
EXPECTED_TOKEN = os.getenv("MCP_TOKEN")

def authenticate(token):
    if token != EXPECTED_TOKEN:
        raise PermissionError(
            "Authentication failed"
        )
    return True

