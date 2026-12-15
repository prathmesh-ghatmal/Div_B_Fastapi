from fastapi import FastAPI

app = FastAPI()

@app.get("/greet")
def test():
    return{
        "message":"server is running"
    }

# we use post for 
@app.post("/greet")
def demo(a:int,b:int):
    return{
        "result" :a+b
    }


