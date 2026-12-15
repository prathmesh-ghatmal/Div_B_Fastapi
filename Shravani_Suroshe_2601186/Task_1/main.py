from fastapi import FastAPI

app = FastAPI()

@app.get("/greet")

def test():
    return {
        "message": "server is running"
    }

@app.post("/greet") 

# def test():
#     return {
#         "message": "server is running with post"
#     }

def demo(a:int,b:int):
    return {
        "result" : a+b
    }