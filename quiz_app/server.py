import io
import time
import os
import json
from dotenv import load_dotenv
from fastapi import FastAPI, UploadFile, HTTPException
from fastapi.responses import FileResponse
from groq import Groq, RateLimitError
from pypdf import PdfReader
from pydantic import BaseModel, ValidationError, model_validator

load_dotenv()

client = Groq(api_key=os.getenv("GROQ_API_KEY"))


def call_llm(prompt, temperature=1):
    for attempt in range(1, 5):
        try:
            response = client.chat.completions.create(
                model="openai/gpt-oss-20b",
                messages=[{"role": "user", "content": prompt}],
                temperature=temperature,
            )
            return response.choices[0].message.content
        except RateLimitError:
            print("Too many tokens, waiting 15 seconds...")
            time.sleep(15)
    raise HTTPException(status_code=429, detail="Too many requests, please try again in a minute")
app = FastAPI()


@app.get("/")
def home():
    return FileResponse("index.html")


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


def generate_quiz(chapter):
    prompt = f"""Make 10 multiple choice questions from the chapter below.
Use ONLY the chapter. Do not use any other knowledge.
Reply with only JSON and no other words.
Use exactly this shape:
{{"questions": [
  {{"question": "question text", "options": ["a", "b", "c", "d"], "answer": "the text of the correct option"}}
]}}

CHAPTER:
{chapter}"""

    for attempt in range(1, 4):
        result = call_llm(prompt)
        try:
            data = json.loads(result)
            return Quiz(**data)
        except (json.JSONDecodeError, ValidationError):
            print("Bad form, asking again.")
    return None


def check_all(questions, chapter):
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

    reply = json.loads(call_llm(check_prompt, temperature=0))
    return [r.strip().upper().startswith("YES") for r in reply["results"]]


@app.post("/make-quiz")
def make_quiz(file: UploadFile):
    data = file.file.read()
    reader = PdfReader(io.BytesIO(data))

    text = ""
    for page in reader.pages:
        text = text + page.extract_text()
    chapter = text[:6000]

    quiz = generate_quiz(chapter)
    if quiz is None:
        raise HTTPException(status_code=502, detail="Could not make a good quiz")

    results = check_all(quiz.questions, chapter)

    good = []
    for q, ok in zip(quiz.questions, results):
        if ok:
            good.append(q.model_dump())

    return {"questions": good}