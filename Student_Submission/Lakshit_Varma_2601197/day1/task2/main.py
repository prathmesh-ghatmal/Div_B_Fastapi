from fastapi import FastAPI

app = FastAPI()
@app.get("/")
def test():
    return {
        "message":"server is running"
    }

@app.post("/addition")
def addition(a:int,b:int):
    return {
        "message":a+b
    }

@app.post("/substract")
def substraction(a:int,b:int):
    return {
            "message":a-b
        }

@app.post("/multiplication")
def multiply(a:int,b:int):
    return {
            "message":a*b
        }

@app.post("/division")
def division(a:int,b:int):
    if b==0:
        return {"message":"division by zero not allow"}
    return {
            "message":a/b
        }