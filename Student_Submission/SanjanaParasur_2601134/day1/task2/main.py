# from fastapi import FastAPI 
# from pydantic import BaseMode1

# app=FastAPI()
# class input_format(BaseMode1):
#     a:int
#     b:int

# @app.post("/add")
# def add(data:input_format):
#     return{"result":data.a+data.b}

# @app.post("/sub")
# def sub(a:int,b:int):
#     return{"result":data.a-data.b}

# @app.post("/mul")
# def mul(a:int,b:int):
#     return{"result",a*b}

# @app.post("/div")
# def div(a:int,b:int):
#     if b==0:
#         return{"Message":"zero division not allowed"}
#     return{"result",a/b}

from fastapi import FastAPI
from pydantic import BaseModel

app = FastAPI()

class InputFormat(BaseModel):
    a : int
    b: int


@app.post("/add")
def addition(data: InputFormat):
    return {"Result": data.a+data.b}


@app.post("/sub")
def subtr(data: InputFormat):
    return {"Result": data.a - data.b}

@app.post("/mul")
def multi(data: InputFormat):
    return {"Result": data.a*data.b}

@app.post("/div")
def division(data: InputFormat):
    if data.b == 0:
        return {"Message" : "Zero division not allowed!"}

    return {"Result": data.a/data.b}