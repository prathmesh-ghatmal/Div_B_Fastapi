from fastapi import FastAPI
from pydantic import BaseModel   #by default validates the input data
from fastapi.middleware.cors import CORSMiddleware

app=FastAPI()
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_methods=["*"],
    allow_headers=["*"]

)

class input_format(BaseModel):
    a:int
    b:int


@app.post("/add")
def add(data:input_format):
    return{
        "result":data.a+data.b
    }

@app.post("/sub")
def add(data:input_format):
    return{
        "result":data.a-data.b
    }

@app.post("/multi")
def add(data:input_format):
    return{
        "result":data.a*data.b
    }


@app.post("/div")
def add(data:input_format):
    return{
        "result":data.a/data.b
    }