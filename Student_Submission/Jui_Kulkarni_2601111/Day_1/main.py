from fastapi import FastAPI

app=FastAPI()
@app.get("/")

def test():
    return{
        "message":"server is running"
    }
@app.post("/greet")
def test1():
    return{
        "message":"server is running in postman"
    }
@app.post("/greet1")
def demo(a:int,b:int):
    return{
        "result":a+b
    }
