


from fastapi import FastAPI
from fastapi import HTTPException


app = FastAPI(title="Basic FastAPI Demo")

@app.get("/health")
def health():
    return {"Server is Healthy"}

@app.get("/add")
def add(a: int, b: int):
    return {"operation": "add", "a": a, "b": b, "result": a + b}


@app.get("/subtract")
def subtract(a: int, b: int):
    return {"operation": "subtract", "a": a, "b": b, "result": a - b}


@app.get("/multiply")
def multiply(a: int, b: int):
    return {"operation": "multiply", "a": a, "b": b, "result": a * b}


@app.get("/divide")
def divide(a: int, b: int):
    if b == 0:
        raise HTTPException(status_code=400, detail="Division by zero")
    return {"operation": "divide", "a": a, "b": b, "result": a / b}

