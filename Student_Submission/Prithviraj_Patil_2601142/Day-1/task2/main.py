from fastapi import FastAPI

app = FastAPI()

@app.get("/add")
def add(a:int , b:int):
    return{
        "Addition is" : a + b
    }

@app.get("/sub")
def sub(a:int , b:int):
    return{
        "Subtraction is" : a - b
    }

@app.get("/mul")
def mul(a:int , b:int):
    return{
        "Multiplication is" : a * b
    }

@app.get("/div")
def div(a:int , b:int):
    return{
        "Division is" : a // b
    }

