from fastapi import FastAPI

app = FastAPI()

@app.get("/greet")
def test ():
    return {
        "message": "Server is Running"
    }

@app.post("/add")
def trial (a:int,b:int):
    return {
        "message": "Server POSTED",
        "a": a,
        "b": b,
        "result": a+b
    }

@app.post("/sub")
def trial (a:int,b:int):
    return {
        "message": "Server POSTED",
        "a": a,
        "b": b,
        "result": a-b
    }

@app.post("/mul")
def trial (a:int,b:int):
    return {
        "message": "Server POSTED",
        "a": a,
        "b": b,
        "result": a*b
    }

@app.post("/div")
def trial (a:int,b:int):
    return {
        "message": "Server POSTED",
        "a": a,
        "b": b,
        "result": a/b
    }