from fastapi import FastAPI
from pydantic import BaseModel
from fastapi.middleware.cors import CORSMiddleware

app = FastAPI()

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_methods=["*"],
    allow_headers=["*"],
)

class input_format(BaseModel):
    a: int
    b: int



@app.post("/add")
def addition(data: input_format):
    a = data.a
    b = data.b
    return {
        "Addition": a + b
    }


@app.post("/sub")
def subtraction(data: input_format):
    a = data.a
    b = data.b
    return {
        "Subtraction": a - b
    }


@app.post("/mul")
def multiplication(data: input_format):
    a = data.a
    b = data.b
    return {
        "Multiplication": a * b
    }


@app.post("/div")
def division(data: input_format):
    a = data.a
    b = data.b

    if b == 0:
        return {
            "error": "Cannot divide by zero"
        }

    return {
        "Division": a / b
    }
