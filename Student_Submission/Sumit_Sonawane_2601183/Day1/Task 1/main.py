from fastapi import FastAPI

app = FastAPI()

@app.get("/")
def test():
    return{
        "message" : "Server is running"
    }
    
@app.get("/health")
def test():
    return{
        "message" : "health is okay"
    }
    
@app.post("/add")
def test2(a:int,b:int):
    return{
        "result":a+b
    }