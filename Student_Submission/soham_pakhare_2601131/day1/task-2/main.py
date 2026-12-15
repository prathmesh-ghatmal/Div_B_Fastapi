from fastapi import FastAPI

app=FastAPI()

@app.post("/add")
def add(a:int,b:int):
    return{

        "result":a+b
    }

@app.post("/sub")
def add(a:int,b:int):
    return{
        "result":a-b
    }

@app.post("/div")
def div(a:int,b:int):
    return{
        "result":a/b
    }

@app.post("/mult")
def mult(a:int,b:int):
    return{
        "result":a*b
    }