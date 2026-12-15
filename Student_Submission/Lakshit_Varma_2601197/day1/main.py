from fastapi import FastAPI

app = FastAPI()

@app.get("/")
def test():
    return {
        "message": "server is running"
    }

@app.get("/home")
def test2():
    return{
        "message":"second time is running"
    }

@app.get("/healthcheck")
def test3():
    return{
        "message":"raunak is helathy"
    }
@app.get("/greet")
def test4():
    return{
        "message":"server is running with get method"
    }

@app.post("/greet")
def demo(a:int,b:int):
    return{
        "result":a+b
    }