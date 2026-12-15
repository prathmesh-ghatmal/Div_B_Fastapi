from fastapi import FastAPI

app = FastAPI()

@app.get("/")
def root():
    return {
        "message": "server is running"
    }

@app.get('/add')
def add(a : int, b: int):
    return { "result" :  a + b}

@app.get("/subtract")
def minus(a: int, b: int):
    return { "result": a - b}

@app.get("/multiply")
def multiply(a: int, b: int):
    return { "result" : a * b}

@app.get("/divide")
def divide(a: int, b: int):
    if b  == 0:
        return { "error": "denomitor cannot be zero"}
    return { "result": a / b}