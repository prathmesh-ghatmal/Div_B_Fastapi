from fastapi import FastAPI
from pydantic import BaseModel
from fastapi.middleware.cors import CORSMiddleware


class input_format(BaseModel):
    a : int
    b : int

app = FastAPI()



app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

@app.get("/")
def root():
    return {
        "message": "server is running"
    }

@app.post('/add')
def add(data: input_format):
    return { "result" :  data.a + data.b}

@app.post("/subtract")
def minus(data : input_format):
    return { "result": data.a - data.b}

@app.post("/multiply")
def multiply(data : input_format):
    return { "result" : data.a * data.b}

@app.post("/divide")
def divide(data : input_format):
    if data.b  == 0:
        return { "error": "denomitor cannot be zero"}
    return { "result": data.a / data.b}