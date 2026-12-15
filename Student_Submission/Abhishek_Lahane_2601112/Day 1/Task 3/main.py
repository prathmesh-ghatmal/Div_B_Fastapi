
from fastapi import FastAPI
from pydantic import BaseModel
from fastapi.middleware.cors import CORSMiddleware

app = FastAPI()

# CORS Middleware
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_methods=["*"],
    allow_headers=["*"]
)

# Input Model
class input_forma(BaseModel):
    a: int
    b: int


# GET API
@app.get("/greet")
def test():
    return {
        "message": "server is running"
    }


# Addition
@app.post("/add")
def addition(data: input_forma):
    return {
        "result": data.a + data.b
    }


# Subtraction
@app.post("/sub")
def subtraction(data: input_forma):
    return {
        "result": data.a - data.b
    }


# Multiplication
@app.post("/mul")
def multiplication(data: input_forma):
    return {
        "result": data.a * data.b
    }


# Division
@app.post("/div")
def division(data: input_forma):
    if data.b == 0:
        return {
            "result": "Division by zero not allowed!"
        }

    return {
        "result": data.a / data.b
    }
