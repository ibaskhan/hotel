# Sample nested response like Gemini returns.
reply = {"candidates": [{"text": "Idli costs 10 rupees."}]}

# Grab the first candidate's text.
answer = reply["candidates"][0]["text"]

# Print the clean answer.
print(answer)