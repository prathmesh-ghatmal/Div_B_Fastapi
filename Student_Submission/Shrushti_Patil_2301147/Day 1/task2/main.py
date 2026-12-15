
from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from pydantic import BaseModel

app = FastAPI()

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_methods=["*"],
    allow_headers=["*"]
)

class input_format(BaseModel):
    a: int
    b: int

@app.post("/addition")
def add(data: input_format):
    return {
        "result": data.a + data.b
    } 

@app.post("/subtract")
def sub(data: input_format):
    return {
        "result": data.a - data.b
    }

@app.post("/multiply")
def mul(data: input_format):
    return {
        "result": data.a * data.b
    }

@app.post("/division")
def div(data: input_format):
    if data.b == 0:
        return {"error": "Cannot divide by zero"}

    return {
        "result": data.a / data.b
    }
