from fastapi import FastAPI
from fastapi import HTTPException
from pydantic import BaseModel
from fastapi.middleware.cors import CORSMiddleware


app = FastAPI(title="Basic FastAPI Demo")
app.add_middleware(CORSMiddleware, allow_origins=["*"], allow_methods=["*"], allow_headers=["*"])

@app.get("/health")
def health():
    return {"Server is Healthy"}


class InputModel(BaseModel):
  a:int
  b:int


@app.post("/add")
def add(data: InputModel):
    return {"operation": "Add", "a": data.a, "b": data.b, "result": data.a + data.b}

@app.post("/sub")
def sub(data: InputModel):
    return {"operation": "Sub", "a": data.a, "b": data.b, "result": data.a - data.b}


@app.post("/multiply")
def multiply(data: InputModel):
    return {"operation": "Multiply", "a": data.a, "b": data.b, "result": data.a * data.b}


@app.post("/divide")
def divide(data: InputModel):
    if data.b == 0:
        raise HTTPException(status_code=400, detail="Division by zero")
    return {"operation": "Divide", "a": data.a, "b": data.b, "result": data.a / data.b}