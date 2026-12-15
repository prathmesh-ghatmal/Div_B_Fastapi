from fastapi import FastAPI, HTTPException
from pydantic import BaseModel

app = FastAPI()

class Input_format(BaseModel):
    a: int
    b: int

@app.post("/add")
def add(data: Input_format):
    return{
        "Addition is": data.a + data.b
    }

@app.post("/sub")
def sub(data: Input_format):
    return{
        "Subtraction is": data.a - data.b
    }

@app.post("/mul")
def mul(data: Input_format):
    return{
        "Multiplication is": data.a * data.b
    }

@app.post("/div")
def div(data: Input_format):
    if data.b == 0:
        raise HTTPException(status_code=400, detail="Division by zero is not allowed")
    return{
        "Division is": data.a / data.b
    }