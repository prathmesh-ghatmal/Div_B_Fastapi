from fastapi import FastAPI

app = FastAPI()

@app.get("/")
def test ():
    return {
        "message": "Server is Healthy and running"
    }

@app.post("/")
def trial (a:int,b:int):
    return {
        "message": "Server POSTED",
        "a": a,
        "b": b,
        "result": a+b
    }