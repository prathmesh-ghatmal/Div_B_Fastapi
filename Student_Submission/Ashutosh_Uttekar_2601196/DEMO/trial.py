from fastapi import FastAPI

app = FastAPI()

@app.get("/")
def test ():
    return {
        "message": "Server is Healthy and running"
    }

@app.post("/")
def test ():
    return {
        "message": "Server POSTED"
    }

@app.put("/")
def test ():
    return {
        "message": "Server PUT"
    }