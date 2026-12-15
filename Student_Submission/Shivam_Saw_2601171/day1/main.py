from fastapi import FastAPI

from pydantic import BaseModel


# app is my server object of fast api
app = FastAPI()


@app.get("/")
def test():

    return  {
        "Connection sucessfully "
    }


@app.get("/health")
def healthCheck():

    return{
    "message" : "health check sucesss fully"
    }

@app.post("/health")
def postReq():

    return{
        "messaagre" : "Running eith post method "
    }

@app.post("/add")
def add(a:int,b:int):

    return {
        "Result " : a+b
    }