from fastapi import FastAPI

app=FastAPI()

@app.get("/")
def test():
    return {
        "message":"server is running---...---...---..."
    }

@app.get("/health")
def health():
    return{
        "message":"health is ok!"
                }

@app.post("/")
def test():
    return{
        "message":"sever running  with post!"
    }

@app.post("/greet")
def demo(a:int,b:int):
    return{
        "result":a+b
    }