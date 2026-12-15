from fastapi import FastAPI
app=FastAPI()

@app.post("/addition")
def add(a:int,b:int):
    return{
        "result":a+b
    }

@app.post("/subtract")
def sub(a:int,b:int):
    return{
        "result":a-b
    }

@app.post("/multiply")
def mul(a:int,b:int):
    return{
        "result":a*b
    }

@app.post("/division")
def div(a:int,b:int):
    return{
        "result":a/b
    }