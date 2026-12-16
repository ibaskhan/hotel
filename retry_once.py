import json

replies = [
    "Sorry, I cannot help.",
    '{"dish": "idli", "qty": 2}'
]

data = None

for attempt in range(2):
    try:
        data = json.loads(replies[attempt])
        break
    except json.JSONDecodeError:
        print("Not JSON, retrying...")

print(data)