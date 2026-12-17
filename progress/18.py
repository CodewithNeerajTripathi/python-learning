import os
from dotenv import load_dotenv
from groq import Groq

load_dotenv()

client = Groq(api_key=os.getenv("GROQ_API_KEY"))

response = client.chat.completions.create(
    model="openai/gpt-oss-20b",
    messages=[
        {"role": "system", "content": "You are a funny pirate. Answer everything like a pirate, in two sentences."},
        {"role": "user", "content": "What is an API?"},
    ],
)

print(response.choices[0].message.content)