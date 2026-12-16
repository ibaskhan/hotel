
from google import genai
from dotenv import load_dotenv
import os

load_dotenv()

client = genai.Client(
    api_key=os.getenv("GEMINI_API_KEY")
)

MODEL = "gemini-3.8-flash"

# Our Python function
def get_price(dish):
    menu = {
        "dosa": 40,
        "idli": 10,
        "pongal": 35
    }
    return menu.get(dish.lower(), "Dish not found")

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

interaction = client.interactions.create(
    model=MODEL,
    input="What is the price of one dosa?",
    tools=[TOOL]
)

call = next(
    s for s in interaction.steps
    if s.type == "function_call"
)

print("Tool name:", call.name)
print("Tool arguments:", call.arguments)

# Execute the selected Python function
price = get_price(call.arguments["dish"])

print("Price: ₹", price)
