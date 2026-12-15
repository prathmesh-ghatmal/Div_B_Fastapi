from fastapi import FastAPI

app=FastAPI()

@app.get("/greet")
def test():
    return{
        "message":"Server is Running"
    }


@app.post("/greet")
def demo(a:int,b:int):
    return {
        "result":a+b
    }