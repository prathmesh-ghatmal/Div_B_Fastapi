from fastapi import FastAPI

app = FastAPI()

@app.get("/")
def home():
    return {"message": "Servar is running"}

@app.get("/health")
def test():
    return{
        "message":"server is running..........."
    }
@app.post("/health")
def demo(a:int,b:int):
    return{
        "result":a+b
    }
