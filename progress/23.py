import os
import json
from dotenv import load_dotenv
from groq import Groq

load_dotenv()

client = Groq(api_key=os.getenv("GROQ_API_KEY"))

prompt = """Make 1 maths question for class 6 on fractions. Easy level.
Reply with only JSON and no other words.
Use exactly these labels:
question: the question text
options: a list of 4 texts
answer: the text of the correct option"""

messages = [
    {"role": "user", "content": prompt}
]

response = client.chat.completions.create(
    model="openai/gpt-oss-20b",
    messages=messages,
)

text = response.choices[0].message.content
print(type(text))

data = json.loads(text)
print(type(data))
print(data["question"])
print(data["options"])
print(data["answer"])