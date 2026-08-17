import time
from google import genai
from dotenv import load_dotenv
import os

load_dotenv()

client = genai.Client(
    api_key=os.environ.get("GEMENI_API_KEY")
)
start = time.time()
respone = client.interactions.create(
    model="gemini-3.6-flash",
    input="who are you?"
)

print(respone.output_text)
end = time.time()

print(f"Time taken: {end - start:.2f} seconds")