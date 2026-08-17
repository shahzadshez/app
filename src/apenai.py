from openai import OpenAI
from dotenv import load_dotenv
import os

load_dotenv()

client = OpenAI(
    api_key = os.getenv("AWS_BEARER_TOKEN_BEDROCK"),
    base_url = os.getenv("OPENAI_BASE_URL")
)


response = client.chat.completions.create(
        # model = 'openai.gpt-oss-20b-1',
        model = 'openai.gpt-oss-120b',
        messages = [
            {"role": "system", "content": "You are a helpful assistant."},
            {"role": "user", "content": "What is the capital of France?"} 
        ]
    )

response1 = response.choices[0].message.content
response2 = response
print(response1)
print(response2)