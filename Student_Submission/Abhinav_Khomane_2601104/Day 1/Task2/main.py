from fastapi import FastAPI


app=FastAPI()

@app.post("/add")
def add(a:int,b:int):
    return {
        "addition": a+b
    }

@app.post("/substraction")
def sub(a:int,b:int):
    return{
        "substraction": a - b
    }

@app.post("/multiplication")
def mul(a:int,b:int):
    return{
        "result":a*b
    }