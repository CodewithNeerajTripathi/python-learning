import os
from dotenv import load_dotenv
from groq import Groq

load_dotenv()

client = Groq(api_key=os.getenv("GROQ_API_KEY"))

messages = [
    {"role": "system", "content": "You are a friendly teacher. Use short, simple sentences."}
]

while True:
    text = input("You: ")
    if text == "quit":
        break

    messages.append({"role": "user", "content": text})

    response = client.chat.completions.create(
        model="openai/gpt-oss-20b",
        messages=messages,
    )

    reply = response.choices[0].message.content
    print("LLM:", reply)

    messages.append({"role": "assistant", "content": reply})