from fastapi import FastAPI
from pydantic import BaseModel
from fastapi.middleware.cors import CORSMiddleware

app = FastAPI()
app.add_middleware(
    CORSMiddleware,
        allow_origins=["*"],
        allow_methods=["*"],
        allow_headers=["*"],
        allow_credentials=True
    
)
class  input_format(BaseModel):
    a :int
    b :int

@app.post("/addition")
def addition(data: input_format):
    return {
        "result":data.a + data.b
    }

@app.post("/subtraction")
def subtraction(data: input_format):
    return {
        "result":data.a - data.b
    }

@app.post("/multiplication")
def mutiplication(data:input_format):
    return {
        "result":data.a * data.b
    }

@app.post("/division")
def mutiplication(data:input_format):
    if data.b == 0:
        return {
            "response":"Zero Division Error"
        }
    return {
        "result":data.a / data.b
    }

#   main.py