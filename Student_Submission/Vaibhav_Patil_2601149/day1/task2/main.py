# add sub multiple division

from fastapi import FastAPI

app = FastAPI()

@app.post("/add")
def add(a: float, b: float):
    return {"addition result" :a+b}

@app.post("/subtract")
def subtract(a: float, b: float):
    return {"subtraction result" :a - b}

@app.post("/multiply")
def multiply(a: float, b: float):
    return {"multiplication result"  :a * b}

@app.post("/divide")
def divide(a: float, b: float):
    return { "division result" :a/b}