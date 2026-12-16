from dotenv import load_dotenv
load_dotenv()

from langchain.agents import create_agent
from langchain_google_genai import ChatGoogleGenerativeAI
from langchain.tools import tool

MODEL = "gemini-3.8-flash"

MENU = {
    "idli": 10,
    "dosa": 40,
    "vada": 12
}

@tool
def get_price(dish: str) -> int:
    """Return the rupee price of one dish."""
    return MENU.get(dish.lower(), 0)

model = ChatGoogleGenerativeAI(model=MODEL)

agent = create_agent(
    model=model,
    tools=[get_price],
    system_prompt="You are a tiffin order clerk. Be brief."
)

result = agent.invoke({
    "messages": [
        {"role": "user", "content": "What is the price of 2 dosa?"}
    ]
})

content = result["messages"][-1].content

if isinstance(content, list):
    for item in content:
        if isinstance(item, dict) and item.get("type") == "text":
            print(item["text"])
else:
    print(content)