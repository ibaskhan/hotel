from dotenv import load_dotenv
from google import genai

load_dotenv()

MODEL = "gemini-3.5-flash-lite"

client = genai.Client()

prompt = 'Reply ONLY as JSON with keys "dish" and "qty". Customer: 2 idli please'

reply = client.interactions.create(
    model=MODEL,
    input=prompt
)

print(reply.output_text)