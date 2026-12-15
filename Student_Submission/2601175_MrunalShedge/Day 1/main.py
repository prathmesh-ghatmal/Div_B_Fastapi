# from fastapi import FastAPI

# app=FastAPI()

# @app.get("/greet")
# def test():
#     return{
#         "message":"server is running"
#     }

# @app.get("/health")
# def health_check():
#     return {"Health": "Health is healthy"}

# @app.post("/add")
# def demo(a:int,b:int):
#     return{
#         "result":a+b
#     }



from fastapi import FastAPI
from pydantic import BaseModel
from fastapi.middleware.cors import CORSMiddleware

app = FastAPI()
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_methods=["*"],
    allow_headers=["*"],
)

class input_format(BaseModel):
    a: int
    b: int

@app.get("/greet")
def test ():
    return {
        "message": "Server is Running"
    }

@app.post("/add")
def trial (data: input_format):
    return {
        "result": data.a + data.b
    }

@app.post("/sub")
def trial (data: input_format):
    return {
        "result": data.a - data.b
    }

@app.post("/mul")
def trial (data: input_format):
    return {
        "result": data.a * data.b
    }

@app.post("/div")
def trial ( data: input_format):
    if data.b == 0:
        return {
            "error": "Cannot divide by zero"
        }
    return {
        "result": data.a / data.b
    }