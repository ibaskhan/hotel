
from google import genai
from dotenv import load_dotenv

load_dotenv()

MODEL = "gemini-3.8-flash"

client = genai.Client()

log = []

for turn in range(3):

    conversation = "\n".join(log)

    reply = client.interactions.create(
        model=MODEL,
        input=f"""
You are a tiffin order agent.

Customer order: 2 idli.

Previous conversation:
{conversation}

Give only ONE next action.
Do not repeat previous questions.
If order is complete, reply DONE.
"""
    )

    text = reply.output_text

    log.append(text)

    print(text)

    if "DONE" in text:
        break
