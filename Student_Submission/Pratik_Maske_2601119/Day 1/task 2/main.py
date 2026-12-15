
from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from pydantic import BaseModel

app = FastAPI()

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_methods=["*"],
    allow_headers=["*"],
)

class Numbers(BaseModel):
    a: float
    b: float

@app.post("/add")
def addition(data: Numbers):
    return {"result": data.a + data.b}

@app.post("/subtract")
def subtraction(data: Numbers):
    return {"result": data.a - data.b}

@app.post("/multiply")
def multiplication(data: Numbers):
    return {"result": data.a * data.b}

@app.post("/divide")
def division(data: Numbers):
    if data.b == 0:
        return {"error": "Cannot divide by zero"}
    return {"result": data.a / data.b}
