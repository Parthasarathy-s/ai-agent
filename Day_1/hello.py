from dotenv import load_dotenv
from openai import OpenAI
import os

load_dotenv()

client = OpenAI(
    api_key=os.getenv('BASE_URL'),
    base_url=os.getenv('API_KEY')
)

resp = client.chat.completions.create(
    model=os.getenv('MODEL'),
    messages=[
        {
            "role": "user",
            "content": "What is AI?"
        }
    ]
)

print(resp.choices[0].message.content)