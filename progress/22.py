import os
from dotenv import load_dotenv
from groq import Groq

load_dotenv()

client = Groq(api_key=os.getenv("GROQ_API_KEY"))

messages = [
{"role": "user", "content": "Write a short story about a cat who learns Python, in about 150 words."}
]

stream = client.chat.completions.create(
    model="openai/gpt-oss-20b",
    messages=messages,
    stream=True,
)

for chunk in stream:
    text = chunk.choices[0].delta.content
    if text:
        print(text, end="", flush=True)