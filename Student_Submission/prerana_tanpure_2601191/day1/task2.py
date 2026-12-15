from fastapi import FastAPI
from pydantic import BaseModel

app = FastAPI()
class input_forma(BaseModel):
    a:int
    b:int

@app.get("/add")
def add(data:input_forma):
    return {
        "result":data.a+data.b
    }
@app.get("/sub")
def sub(data:input_forma):
    return{
        "result":data.a-data.b
    }
@app.get("/mul")
def mul(data:input):
    return{
        "result":data.a*data.b
    }
@app.get("/div")
def div(data:input_forma):
    return{
        "result":data.a/data.b
    }