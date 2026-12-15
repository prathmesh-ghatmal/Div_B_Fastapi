from fastapi import FastAPI

app=FastAPI()

@app.get("/greet")
def test():
    return{
        "message":"server is running"
    }

@app.get("/health")
def test():
    return{
        "message":"Server Check: Server is healthy"
    }

@app.post("/greet")
def test(a:int,b:int):
    return{
        "result":a+b
    }


