from fastapi import FastAPI
from pydantic import BaseModel
from fastapi.middleware.cors import CORSMiddleware

app = FastAPI()

class InputFormat(BaseModel):
    a: float
    b: float

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],  # Allows all origins for local development
    allow_credentials=True,
    allow_methods=["*"],  # Allows POST, OPTIONS, etc.
    allow_headers=["*"],  # Allows Content-Type header
)

@app.post("/add")
def add(data: InputFormat):
    return {"result": data.a + data.b}

@app.post("/sub")
def sub(data: InputFormat):
    return {"result": data.a - data.b}

@app.post("/mul")
def mul(data: InputFormat):
    return {"result": data.a * data.b}

@app.post("/div")
def div(data: InputFormat):
    if data.b == 0:
        return {"error": "Zero division not allowed!"}

    return {"result": data.a / data.b}