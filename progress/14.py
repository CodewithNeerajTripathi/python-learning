from fastapi import FastAPI

app = FastAPI()

@app.get("/")
def home():
    return {"message": "Hello from my kitchen"}

@app.get("/hello")
def hello():
    return {"message": "Hello Neeraj"}
@app.get("/hello/{name}")
def hello_