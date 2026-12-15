from fastapi import FastAPI

app = FastAPI()


@app.get("/greet")
def test():
    return {"message": "Server is Running"}

# @app.post("/greet")
# def test1():
#     return {"message": "Running post method"}

@app.post("/greet")
def demo(a,b):
    return{
        "result":a+b
    }