from dotenv import load_dotenv
from google import genai

load_dotenv()

MODEL = "gemini-3.5-flash-lite"

client = genai.Client()

reply = client.interactions.create(
    model=MODEL,
    input="Say hello to the tiffin shop in one short line."
)

print(reply.output_text)