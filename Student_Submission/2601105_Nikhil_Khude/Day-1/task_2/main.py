from fastapi import FastAPI

app = FastAPI()

@app.post("/add")
def addition(a: int, b: int):
    return {"result": a + b}

@app.post("/subtract")
def subtraction(a: int, b: int):
    return {"result": a - b}

@app.post("/multiply")
def multiplication(a: int, b: int):
    return {"result": a * b}

@app.post("/divide")
def division(a: int, b: int):
    if b == 0:
        return {"error": "Cannot divide by zero"}
    return {"result": a / b}