import os
from dotenv import load_dotenv
from groq import Groq

load_dotenv()

client = Groq(api_key=os.getenv("GROQ_API_KEY"))

# Call 1: tell my name
r1 = client.chat.completions.create(
    model="openai/gpt-oss-20b",
    messages=[
        {"role": "user", "content": "My name is Neeraj."},
    ],
)
print("Call 1:", r1.choices[0].message.content)

# Call 2: ask my name, but send NOTHING from call 1
r2 = client.chat.completions.create(
    model="openai/gpt-oss-20b",
    messages=[
        {"role": "user", "content": "My name is Neeraj."},
        {"role": "assistant", "content": r1.choices[0].message.content},
        {"role": "user", "content": "What is my name?"},
    ],
)
print("Call 2:", r2.choices[0].message.content)