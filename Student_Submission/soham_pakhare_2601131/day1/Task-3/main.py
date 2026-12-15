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

class input_from(BaseModel):
    a:int
    b:int

@app.post("/add")
def add(data:input_from):
    return{
        "result":data.a+data.b
    }

@app.post("/sub")
def sub(data:input_from):
    return{
        "result":data.a-data.b
    }

@app.post("/div")
def sub(data:input_from):
    return{
        "result":data.a//data.b
    }

@app.post("/mul")
def sub(data:input_from):
    return{
        "result":data.a*data.b
    }