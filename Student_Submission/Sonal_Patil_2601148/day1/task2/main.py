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

@app.get("/")
def test ():
    return {
        "message": "Server is running"
    }

@app.post("/add")
def trial (data: input_format):
    return {
        "result": data.a+ data.b
    }

@app.post("/sub")
def trial (data: input_format):
    return {
        "result": data.a- data.b
    }

@app.post("/mul")
def trial (data: input_format):
    return {
        "result": data.a* data.b
    }

@app.post("/div")
def trial (data: input_format):
    return{
        "result": data.a/ data.b
    }


