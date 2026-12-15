from fastapi import FastAPI

app = FastAPI()

@app.get("/main")
def test():
    return{
        "message" : "Server is running..."
    }

@app.get("/health")
def health():
    return{
        "message" : "Health is all right..."
    }

@app.post("/health")
def health(a: int, b: int):
    return {"result": a + b}