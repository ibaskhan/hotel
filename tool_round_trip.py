
# Import the official Google Gemini library.
from google import genai

# Load json so the tool result can travel as JSON text.
import json

# Load API key from .env
from dotenv import load_dotenv
load_dotenv()

# Create the client.
client = genai.Client()

MODEL = "gemini-3.8-flash"

# Describe the tool.
TOOL = {
    "type": "function",
    "name": "get_price",
    "description": "Get the rupee price of one dish.",
    "parameters": {
        "type": "object",
        "properties": {
            "dish": {"type": "string"}
        },
        "required": ["dish"]
    }
}

# Ask Gemini to pick a tool.
interaction = client.interactions.create(
    model=MODEL,
    input="What is the price of one dosa?",
    tools=[TOOL]
)

# Find the function call.
call = next(
    s for s in interaction.steps
    if s.type == "function_call"
)

# Execute the Python price lookup.
price = {
    "idli": 10,
    "dosa": 40,
    "vada": 12
}.get(call.arguments["dish"], 0)

# Send the result back to Gemini.
final = client.interactions.create(
    model=MODEL,
    previous_interaction_id=interaction.id,
    tools=[TOOL],
    input=[{
        "type": "function_result",
        "name": call.name,
        "call_id": call.id,
        "result": [
            {
                "type": "text",
                "text": json.dumps(price)
            }
        ]
    }]
)

# Print final answer.
print(final.output_text)
