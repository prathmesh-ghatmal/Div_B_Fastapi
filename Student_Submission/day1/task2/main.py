from fastapi import FastAPI
from pydantic import BaseModel
from fastapi.middleware.cors import CORSMiddleware

app = FastAPI()

app.add_middleware(
CORSMiddleware,
allow_origins=["*"],
allow_methods=["*"],
allow_headers=["*"]
)


class InputFormat(BaseModel):
    a : int
    b: int


@app.post("/add")
def addition(data: InputFormat):
    return {"Result": data.a+data.b}


@app.post("/sub")
def subtr(data: InputFormat):
    return {"Result": data.a - data.b}

@app.post("/mul")
def multi(data: InputFormat):
    return {"Result": data.a*data.b}

@app.post("/div")
def division(data: InputFormat):
        if data.b == 0:
            return {"Message" : "Zero division not allowed!"}
            return {"Result" : "Zero division not allowed!"}

        return {"Result": data.a/data.b}