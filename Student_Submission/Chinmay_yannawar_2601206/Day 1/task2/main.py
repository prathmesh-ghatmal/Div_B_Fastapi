from fastapi import FastAPI

app = FastAPI()

@app.post("/add")
def trial (a:int,b:int):
    return {
        "result" :a+b
    }

@app.post("/sub")
def trial (a:int,b:int):
    return {
        "result" :a-b
    }

@app.post("/mul")
def trial (a:int,b:int):
    return {
        "result" :a*b
    }

@app.post("/div")
def trial (a:int,b:int):
    return {
        "result" :a/b
    }