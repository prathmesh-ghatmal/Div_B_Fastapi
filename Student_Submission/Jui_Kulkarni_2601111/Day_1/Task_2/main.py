
from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from pydantic import BaseModel

app = FastAPI()

class input_format(BaseModel):
    a: int
    b: int

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_methods=["*"],
    allow_headers=["*"]
)

@app.post("/add")
def demo(data: input_format):
    return {
        "result": data.a + data.b
    }

@app.post("/sub")
def demo(data: input_format):
    return {
        "result": data.a - data.b
    }

@app.post("/mul")
def demo(data: input_format):
    return {
        "result": data.a * data.b
    }

@app.post("/divide")
def demo3(data: input_format):
    if data.b == 0:
        return {"error": "Cannot divide by zero"}
    else:
        return {
            "result": data.a / data.b
        }
