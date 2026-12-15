from fastapi import FastAPI
 
app = FastAPI()
@app.get("/addition")
def addition(a:int,b:int):
    return {
        "result":a+b
    }

@app.get("/subtraction")
def subtraction(a:int,b:int):
    return {
        "result":a-b
    }

@app.get("/mutiplication")
def mutiplication(a:int,b:int):
    return {
        "result":a*b
    }

@app.get("/division")
def mutiplication(a:int,b:int):
    if b == 0:
        return {
            "response":"Zero Division Error"
        }
    return {
        "result":a//b
    }

