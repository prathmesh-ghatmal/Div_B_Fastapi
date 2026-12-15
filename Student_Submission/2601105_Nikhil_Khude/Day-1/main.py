from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware

app = FastAPI()

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"]
)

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