from fastapi import FastAPI
from pydantic import BaseModel
app = FastAPI()

class input_format(BaseModel):
    a: int
    b: int  
@app.post("/add")
def addition(data: input_format):
    return {"result": data.a + data.b}

@app.post("/subtract")
def subtraction(data: input_format):
    return {"result": data.a - data.b}

@app.post("/multiply")
def multiplication(data: input_format):
    return {"result": data.a * data.b}

@app.post("/divide")
def division(data: input_format):
    if data.b == 0:
        return {"error": "Cannot divide by zero"}
    return {"result": data.a / data.b}