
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

@app.get("/greet")
def test():
    return {
        "message": "Server is Running"
    }

@app.post("/add")
def add(data: input_format):
    return {
        "result": data.a + data.b
    }

@app.post("/sub")
def subtract(data: input_format):
    return {
        "result": data.a - data.b
    }

@app.post("/mul")
def multiply(data: input_format):
    return {
        "result": data.a * data.b
    }

@app.post("/div")
def divide(data: input_format):
    if data.b == 0:
        return {
            "error": "Cannot divide by zero"
        }
    return {
        "result": data.a / data.b
    }
