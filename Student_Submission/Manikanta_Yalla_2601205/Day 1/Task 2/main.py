from fastapi import FastAPI


app = FastAPI()

@app.post("/add")
def addition(a:int, b: int):
    return {"Result": a+b}


@app.post("/sub")
def subtr(a:int, b: int):
    return {"Result": a-b}

@app.post("/mul")
def multi(a:int, b:int):
    return {"Result": a*b}

@app.post("/div")
def division(a : int, b: int):
    if b == 0:
        return {"Message" : "Zero division not allowed!"}

    return {"Result": a/b}