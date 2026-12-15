from fastapi import FastAPI
app=FastAPI()

@app.post("/add")
def add(a:int,b:int):
    return{"result":a+b}

@app.post("/sub")
def sub(a:int,b:int):
    return{"result: ",a-b}
@app.post("/mul")
def mul(a:int,b:int):
    return{"result:",a*b}
@app.post("/div")
def div(a:int,b:int):
    if b==0:
        return{"message":"zero divison not allowed"}
    return("result:",a/b)