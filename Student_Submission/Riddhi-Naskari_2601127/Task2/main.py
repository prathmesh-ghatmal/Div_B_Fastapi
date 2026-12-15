from fastapi import FastAPI, HTTPException

app = FastAPI()

@app.get("/")
def home():
    return {
        "message": "Calculator API is running"
    }

# 1. Addition
@app.post("/add")
def addition(a: float, b: float):
    return {
        "operation": "addition",
        "result": a + b
    }

# 2. Subtraction
@app.post("/subtract")
def subtraction(a: float, b: float):
    return {
        "operation": "subtraction",
        "result": a - b
    }

# 3. Multiplication
@app.post("/multiply")
def multiplication(a: float, b: float):
    return {
        "operation": "multiplication",
        "result": a * b
    }

# 4. Division
@app.post("/divide")
def division(a: float, b: float):
    if b == 0:
        raise HTTPException(
            status_code=400,
            detail="Division by zero is not allowed"
        )

    return {
        "operation": "division",
        "result": a / b
    }