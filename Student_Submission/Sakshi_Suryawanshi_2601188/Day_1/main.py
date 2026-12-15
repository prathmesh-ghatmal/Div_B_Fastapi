from fastapi import FastAPI

app = FastAPI()

@app.get("/")
def test():
    return{
        "message" : "server is running"
    }
    

@app.get("/healthy")
def test2():
    return{
        "message" : "server is healthy"
    }
    
    
@app.post("/healthy")
def test3(a : int,b:int):
    return{
        "result" : a+b
    }