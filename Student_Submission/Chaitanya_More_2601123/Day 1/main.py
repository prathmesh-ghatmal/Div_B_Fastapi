from fastapi import FastAPI

app = FastAPI()
@app.get("/main")
def test():
    return{
        "message" : "Server is running..."
    }

@app.post("/greet")
def demo(a:int,b:int):
    return{
        "result":a+b
    }