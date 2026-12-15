from fastapi import FastAPI # type: ignore
from pydantic import BaseModel # type: ignore
from fastapi.middleware.cors import CORSMiddleware # type: ignore


app = FastAPI()

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_methods=["*"],
    allow_headers=["*"],
)

class input_format(BaseModel):
    a:int
    b:int

@app.get("/")
def test():
    return {
        "message":"server is running"
    }

@app.post("/addition")
def addition(data:input_format):
    return {
        "message":data.a+data.b
    }

@app.post("/substract")
def substraction(data:input_format):
    return {
            "message":data.a-data.b
        }

@app.post("/multiplication")
def multiply(data:input_format):
    return {
            "message":data.a*data.b
        }

@app.post("/division")
def division(data:input_format):
    if data.b==0:
        return {"message":"division by zero not allow"}
    return {
            "message":data.a/data.b
        }