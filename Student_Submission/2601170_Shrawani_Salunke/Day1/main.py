from fastapi import FastAPI
app=FastAPI()
@app.get("/")
def test():
    return {
        "message" :"server is running"
    }
@app.get("/healthy")
def healthy():
    return {
        "message" :"server is healthy"
    }
@app.post("/greet")
def demo(a:int,b:int):
    return {
        "result" :a+b
    }
