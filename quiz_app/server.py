import io
import time
import base64
import pymupdf
import os
import json
from dotenv import load_dotenv
from fastapi import FastAPI, UploadFile, HTTPException, Form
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


VISION_MODEL = "qwen/qwen3.8-27b"


def image_to_text(png_bytes, media_type="image/png"):
    b64 = base64.b64encode(png_bytes).decode("utf-8")
    for attempt in range(1, 5):
        try:
            response = client.chat.completions.create(
                model=VISION_MODEL,
                messages=[
                    {
                        "role": "user",
                        "content": [
                            {"type": "text", "text": "Write down all the text you can see in this image. Reply with only the text."},
                            {"type": "image_url", "image_url": {"url": f"data:{media_type};base64,{b64}"}},
                        ],
                    }
                ],
            )
            return response.choices[0].message.content
        except RateLimitError:
            print("Too many tokens, waiting 15 seconds...")
            time.sleep(15)
    raise HTTPException(status_code=429, detail="Too many requests, please try again in a minute")


def pdf_pages_to_text(data, max_pages=3):
    doc = pymupdf.open(stream=data, filetype="pdf")
    parts = []
    for i in range(min(max_pages, len(doc))):
        picture = doc[i].get_pixmap(dpi=120)
        parts.append(image_to_text(picture.tobytes("png")))
    return "\n".join(parts)


def extract_json(text):
    start = text.find("{")
    end = text.rfind("}")
    if start == -1 or end == -1:
        raise ValueError("No JSON found")
    return json.loads(text[start:end + 1])


def generate_quiz(chapter, count=10, level="medium", language="English"):
    prompt = f"""Make {count} multiple choice questions from the chapter below.
The level is {level}. Write the questions and options in the same language as the chapter: a Hindi chapter gets Hindi questions, an English chapter gets English questions.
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
            data = extract_json(result)
            return Quiz(**data)
        except (ValueError, ValidationError):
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

    for attempt in range(1, 4):
        raw = call_llm(check_prompt, temperature=0)
        try:
            reply = extract_json(raw)
            results = [r.strip().upper().startswith("YES") for r in reply["results"]]
            if len(results) == len(questions):
                return results
        except (ValueError, KeyError):
            pass
        print("Checker gave a bad reply, asking again. It said:", raw[:200])

    raise HTTPException(status_code=502, detail="Could not check the quiz, please try again")


@app.post("/make-quiz")
def make_quiz(
    file: UploadFile,
    count: int = Form(10),
    level: str = Form("medium"),
    language: str = Form("English"),
):
    t0 = time.time()
    count = max(3, min(count, 15))
    if level not in ["easy", "medium", "hard"]:
        level = "medium"
    if language not in ["English", "Hindi"]:
        language = "English"
    data = file.file.read()
    kind = file.content_type or ""

    if kind.startswith("image/"):
        text = image_to_text(data, media_type=kind)
    else:
        reader = PdfReader(io.BytesIO(data))
        text = ""
        for page in reader.pages:
            text = text + (page.extract_text() or "")
        if len(text.strip()) < 300:
            print("No real text in the PDF, reading the pages as pictures...")
            text = pdf_pages_to_text(data)

    chapter = text[:6000]
    print("Chapter letters:", len(chapter.strip()))
    print("Time to read the file:", round(time.time() - t0, 1), "seconds")

    if len(chapter.strip()) < 300:
        raise HTTPException(status_code=400, detail="Could not read enough text from this file.")

    quiz = generate_quiz(chapter, count, level, language)
    if quiz is None:
        raise HTTPException(status_code=502, detail="Could not make a good quiz")

    print("Time until questions are written:", round(time.time() - t0, 1), "seconds")
    results = check_all(quiz.questions, chapter)
    print("Time until checking is done:", round(time.time() - t0, 1), "seconds")

    good = []
    for q, ok in zip(quiz.questions, results):
        if ok:
            good.append(q.model_dump())

    return {"questions": good}