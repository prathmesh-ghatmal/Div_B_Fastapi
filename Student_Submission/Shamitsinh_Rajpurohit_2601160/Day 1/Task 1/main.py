from fastapi import FastAPI

app = FastAPI()

@app.get("/greet")
def test():
    return {
        "message": "server is running"
    }

@app.get("/health")
def healthcheck():
    return{
        "message":"server is  healthy"
    }

@app.post("/greet")
def demo(a,b):
    return{
        "result":int(a)+int(b)
    }