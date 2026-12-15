# add, sub, mul , divi

from fastapi import FastAPI


app  = FastAPI()


@app.post("/addition")
def addition(a:int,b:int):
    return{

        "addition " : a+b

    } 


@app.post("/substraction")
def substraction(a:int,b:int):
    return{
        "substraction " :  a - b

    }

@app.post("/multiplication")
def multiplication(a:int,b:int):
    return {
        "multiplication ": a * b
    }


@app.post("/division")
def division(a:int,b:int):

    return{
        "division": a // b
    }