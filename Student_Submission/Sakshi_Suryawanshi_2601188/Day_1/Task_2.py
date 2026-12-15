from fastapi import FastAPI, HTTPException
from fastapi.middleware.cors import CORSMiddleware
from pydantic import BaseModel

app = FastAPI()

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_methods=["*"],
    allow_headers=["*"],
)

class input_form(BaseModel):
    a: int
    b: int

@app.post("/add")
def add(data: input_form):
    return {"result": data.a + data.b}

@app.post("/sub")
def sub(data: input_form):
    return {"result": data.a - data.b}

@app.post("/div")
def div(data: input_form):
    if data.b == 0:
        raise HTTPException(status_code=400, detail="Cannot divide by zero")
    return {"result": data.a / data.b}

@app.post("/mul")
def mul(data: input_form):
    return {"result": data.a * data.b}