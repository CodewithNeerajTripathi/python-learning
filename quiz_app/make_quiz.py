import os
import json
from dotenv import load_dotenv
from groq import Groq
from pypdf import PdfReader
from pydantic import BaseModel, ValidationError, model_validator

load_dotenv()

client = Groq(api_key=os.getenv("GROQ_API_KEY"))


class Question(BaseModel):
    question: str
    options: list[str]
    answer: str

    @model_validator(mode="after")
    def check_rules(self):
        if len(self.options) != 4:
            raise ValueError("options must have exactly 4 items")
        if self.answer not in self.options:
            raise ValueError("answer must be one of the options")
        return self


class Quiz(BaseModel):
    questions: list[Question]


reader = PdfReader("chapter.pdf")
text = ""
for page in reader.pages:
    text = text + page.extract_text()

chapter = text[:6000]

prompt = f"""Make 10 multiple choice questions from the chapter below.
Use ONLY the chapter. Do not use any other knowledge.
Reply with only JSON and no other words.
Use exactly this shape:
{{"questions": [
  {{"question": "question text", "options": ["a", "b", "c", "d"], "answer": "the text of the correct option"}}
]}}

CHAPTER:
{chapter}"""

def check_all(questions):
    numbered = ""
    for i, q in enumerate(questions, start=1):
        numbered = numbered + f"{i}. {q.question} Options: {q.options} Chosen answer: {q.answer}\n"

    check_prompt = f"""You are a strict teacher. Use ONLY the chapter below.
For each numbered question, decide if the chosen answer is correct and clearly supported by the chapter.
Reply with only JSON like {{"results": ["YES", "NO"]}} with exactly {len(questions)} items, in the same order as the questions.

QUESTIONS:
{numbered}
CHAPTER:
{chapter}"""

    response = client.chat.completions.create(
        model="openai/gpt-oss-20b",
        messages=[{"role": "user", "content": check_prompt}],
        temperature=0,
    )
    reply = json.loads(response.choices[0].message.content)
    return [r.strip().upper().startswith("YES") for r in reply["results"]]


quiz = None
for attempt in range(1, 4):
    print("Try", attempt)
    response = client.chat.completions.create(
        model="openai/gpt-oss-20b",
        messages=[{"role": "user", "content": prompt}],
    )
    result = response.choices[0].message.content

    try:
        data = json.loads(result)
        quiz = Quiz(**data)
        break
    except (json.JSONDecodeError, ValidationError) as error:
        print("Bad form, asking again.")

if quiz is None:
    print("Could not get a good quiz after 3 tries.")
else:
    print("Questions found:", len(quiz.questions))
    results = check_all(quiz.questions)

    good = []
    for q, ok in zip(quiz.questions, results):
        print(ok, "-", q.question)
        if ok:
            good.append(q)

    print("Good questions kept:", len(good), "out of", len(quiz.questions))
print("Position of 1779:", chapter.find("1779"))
print("Position of oxygen:", chapter.find("oxygen"))