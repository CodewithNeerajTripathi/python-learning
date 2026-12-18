import os
from dotenv import load_dotenv
from groq import Groq

load_dotenv()

client = Groq(api_key=os.getenv("GROQ_API_KEY"))
prompt = """Make 3 maths questions for class 6 on fractions. Easy level.
Use exactly this shape for each question:

Question: What is 1/2 + 1/2?
A) 1
B) 2
C) 1/4
D) 0
Answer: A

Do not add any explanation."""

messages = [ 
]
response = client.chat.completions.create(
    model="openai/gpt-oss-20b",
    messages=messages,
)
print(response.choices[0].message.content)