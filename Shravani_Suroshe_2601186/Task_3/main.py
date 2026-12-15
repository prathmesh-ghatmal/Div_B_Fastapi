

from fastapi import FastAPI
from pydantic import BaseModel
from fastapi.middleware.cors import CORSMiddleware

app = FastAPI()
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_methods=["*"],
    allow_headers=["*"],
)

class input_format(BaseModel):
    num1:int
    num2:int

@app.get("/")
def test():
    return {
        "message": "server is running"
    }

@app.post("/add")
def add(data: input_format):
    return{
        "result": data.num1+data.num2
    }

@app.post("/subtract")
def subtract(data: input_format):
    return{
        "result": data.num1-data.num2
    }

@app.post("/multiply")
def multiply(data: input_format):
    return{
        "result": data.num1*data.num2
    }

@app.post("/divide")
def divide(data: input_format):
    if data.num2 == 0:
        return {
            "error": "Cannot Divisible by Zero"
        }
    return{
        "result": data.num1/data.num2
    }

