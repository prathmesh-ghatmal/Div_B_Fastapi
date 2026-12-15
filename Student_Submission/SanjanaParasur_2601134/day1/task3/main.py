from fastapi import FastAPI, HTTPException
from fastapi.middleware.cors import CORSMiddleware
from pydantic import BaseModel

app = FastAPI()

# CORS configuration
app.add_middleware(
    CORSMiddleware,
    allow_origins=[
        "http://127.0.0.1:5500",
        "http://localhost:5500",
        "null"
    ],
    allow_credentials=False,
    allow_methods=["*"],
    allow_headers=["*"],
)


class CalculatorInput(BaseModel):
    a: float
    b: float


@app.get("/")
def home():
    return {
        "message": "Welcome to Calculator API",
        "available_apis": [
            "/addition",
            "/subtraction",
            "/multiplication",
            "/division"
        ]
    }


@app.post("/addition")
def addition(data: CalculatorInput):
    return {"result": data.a + data.b}


@app.post("/subtraction")
def subtraction(data: CalculatorInput):
    return {"result": data.a - data.b}


@app.post("/multiplication")
def multiplication(data: CalculatorInput):
    return {"result": data.a * data.b}


@app.post("/division")
def division(data: CalculatorInput):
    if data.b == 0:
        raise HTTPException(
            status_code=400,
            detail="Cannot divide by zero"
        )

    return {"result": data.a / data.b}