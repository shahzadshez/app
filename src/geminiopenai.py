from openai import OpenAI
from dotenv import load_dotenv
import os
import time

load_dotenv()

client = OpenAI(
    api_key=os.environ.get("GEMENI_API_KEY"),
    base_url=os.environ.get("GEMINI_BASE_URL")
)
MODEL_NAME = os.environ.get("GEMINI_MODEL_NAME")

start = time.time()

SYSTEM_PROMPT = """
You are a helpful assistant and your responses should be concise and informative.
You must answer the questions in a detailed manner and provide examples where applicable.
you must answer from the databases given here and not from any other sources. If you don't know the answer, say "I don't know" instead of making up an answer.
"""

response = client.chat.completions.create(
    model = MODEL_NAME,
    messages = [
        {"role": "system", "content": SYSTEM_PROMPT},
        {"role": "user", "content": "explain in detail the solar system"}
        ],
    stream=True
)
for chunk in response:
    content = chunk.choices[0].delta.content
    if content:
        print(content, end="", flush=True)

print() # optional newline at the end
time_taken = time.time() - start
# print(response.choices[0].message.content)
print(f"Time taken: {time_taken:.2f} seconds")