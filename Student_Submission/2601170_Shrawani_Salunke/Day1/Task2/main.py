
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
    num1: int
    num2: int

@app.get("/greet")
def test():
    return {
        "message": "server is running"
    }

@app.post("/add")
def demo(data: input_format):
    return {
        "result": data.num1 + data.num2
    }
