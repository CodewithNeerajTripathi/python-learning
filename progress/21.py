import os
from dotenv import load_dotenv
from groq import Groq

load_dotenv()

client = Groq(api_key=os.getenv("GROQ_API_KEY"))
messages = [
    {"role": "user", "content": "What is an API?"}
]
response = client.chat.completions.create(
    model="openai/gpt-oss-20b",
    messages=messages,
)
print(response)