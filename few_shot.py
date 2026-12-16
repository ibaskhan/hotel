
example_in = "1 dosa"

example_out = '{"dish": "dosa", "qty": 1}'

prompt = f"Example: {example_in} -> {example_out}. Now do: 2 idli"

print(prompt)

# Load json so we can test each reply.
import json

# A fake model: first reply is wrong, second is correct.
replies = ["Sorry, I cannot help.", '{"dish": "idli", "qty": 2}']

# Try up to two times.
for attempt in range(2):

    # Take the next fake reply.
    text = replies[attempt]

    # Try to parse the reply.
    try:
        data = json.loads(text)
        break

    # Catch invalid JSON.
    except json.JSONDecodeError:
        print("not JSON, retrying")

# Print the parsed order.
print(data)
