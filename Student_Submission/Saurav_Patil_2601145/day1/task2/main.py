from fastapi import FastAPI

app = FastAPI()

@app.get("/add")
def home(a:int,b:int):
    return {"result":a+b}

@app.get("/sub")
def test(a:int,b:int):
    return {"result":a-b}

@app.get("/mul")
def test(a:int,b:int):
    return {"result ":a*b}
@app.get("/mul")
def test(a:int,b:int):
    return {"result ":a*b}

@app.get("/div")
def test(a:int,b:int):
    return {"result ":a//b}

