# add, sub, mul , divi

from fastapi import FastAPI
from pydantic import BaseModel

from fastapi.middleware.cors import CORSMiddleware




app  = FastAPI()


app.add_middleware(CORSMiddleware,allow_credentials=["*"] ,allow_headers=["*"], allow_origins=["*"] , allow_methods=["*"])



# due to validation in funtion parameter the url doesnt take input in url it takes in body 
# in postman the data is passed in json body 
class InputFormat(BaseModel):
    a:int
    b:int




@app.post("/addition")
def addition(data:InputFormat):
    #  data is obj of input format
    return{

        "addition" : data.a+ data.b

    } 


@app.post("/substraction")
def substraction(data:InputFormat):
    return{
        "substraction" :  data.a - data.b

    }

@app.post("/multiplication")
def multiplication(data:InputFormat):
    return {
        "multiplication": data.a  * data.b
    }


@app.post("/division")
def division(data:InputFormat):

    return{
        "division": data.a / data.b
    }