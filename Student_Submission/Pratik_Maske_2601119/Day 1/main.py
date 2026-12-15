
from fastapi import FastAPI

app = FastAPI()

@app.get("/")
def home():
    return {"message": "Welcome to my first API"}

@app.post("/greet")
def demo(a:int,b:int):
    return {
        "result":a+b
    }