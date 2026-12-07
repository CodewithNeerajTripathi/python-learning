from fastapi import FastAPI

app = FastAPI()

@app.get("/")
def home():
    return {"message": "Hello from my kitchen"}

@app.get("/hello")
def hello():
    return {"message": "Hello Neeraj"}
@app.get("/hello/{name}")
def hello_name(name: str):
    return {"massage": f"hello {name}"}

from pydantic import BaseModel

class Student(BaseModel):
    name: str
    age: int

@app.post("/students")
def add_student(student: Student):
    return {"message": f"Added {student.name}", "age": student.age}