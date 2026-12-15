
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
    num1: float
    num2: float

@app.get("/greet")
def test():
    return {
        "message": "server is running"
    }

@app.post("/add")
def addition(data: input_format):
    return {
        "result": data.num1 + data.num2
    }

@app.post("/subtract")
def subtraction(data: input_format):
    return {
        "result": data.num1 - data.num2
    }

@app.post("/multiply")
def multiplication(data: input_format):
    return {
        "result": data.num1 * data.num2
    }

@app.post("/divide")
def division(data: input_format):
    if data.num2 == 0:
        return {
            "error": "Cannot divide by zero"
        }

    return {
        "result": data.num1 / data.num2
    }
