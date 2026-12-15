
from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from pydantic import BaseModel

app = FastAPI()

app.add_middleware(
    CORSMiddleware,
    allow_origins=["http://127.0.0.1:5500"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

class Numbers(BaseModel):
    a: int
    b: int

@app.get("/")
def home():
    return {
        "message": "Welcome to FastAPI"
    }

@app.post("/add")
def add(data: Numbers):
    return {
        "result": data.a + data.b
    }

@app.post("/sub")
def sub(data: Numbers):
    return {
        "result": data.a - data.b
    }

@app.post("/multi")
def multi(data: Numbers):
    return {
        "result": data.a * data.b
    }

@app.post("/div")
def div(data: Numbers):
    if data.b == 0:
        return {
            "error": "Division by zero not allowed"
        }
    
    return {
        "result": data.a / data.b
    }
