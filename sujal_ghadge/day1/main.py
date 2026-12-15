from fastapi import FastAPI

app=FastAPI()

@app.get("/")
def test():
    return{
        "message":"server is running"
    }

@app.get("/health")
def test():
    return{
        "message":"Health is fine"
    }


@app.post("/healthabc")#end point
def test():
    return{
        "message":"Post is health is fine"
    }


@app.post("/greet")
def text(a:int,b:int):
    return{
        "result":a+b
    }
          