from fastapi import FastAPI
from pydantic import BaseModel
from fastapi.middleware.cors import CORSMiddleware

app=FastAPI()

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_methods=["*"],
    allow_headers=["*"]
)

class input_forma(BaseModel):
    a:int
    b:int

@app.get("/greet")
def test():
    return{
        "message":"server is running"
    }

@app.post("/add")
def addition(data:input_forma):
    return {
        "result":data.a+data.b
    }

@app.post("/sub")
def subtraction(data:input_forma):
    return {
        "result":data.a-data.b
    }

@app.post("/mul")
def multiplication(data:input_forma):
    return {
        "result":data.a*data.b
    }

@app.post("/div")
def division(data:input_forma):
    return {
        "result":data.a/data.b
    }