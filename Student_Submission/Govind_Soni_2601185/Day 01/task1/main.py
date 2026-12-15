


from fastapi import FastAPI
from fastapi import HTTPException


app = FastAPI(title="Basic FastAPI Demo")


@app.get("/")
def test():
    return {"Hellooooooo this is the Main Page "}


@app.get("/health")
def health():
    return {"Server is Healthy"}



@app.post("/health")
def health():
    return {"Server is Healthy , POST"}

@app.get("/add")
def add(a: int, b: int):
    return {"operation": "add", "a": a, "b": b, "result": a + b}

