# Load json to format the payload.
import json

# Build the request body for an AI prompt.
payload = {
    "model": "gemini-2.5-flash",
    "prompt": "List 2 idli sides."
}

# Print the JSON request body.
print(json.dumps(payload))