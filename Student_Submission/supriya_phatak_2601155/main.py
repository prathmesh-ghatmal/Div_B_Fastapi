from fastapi import FastAPI
from pydantic import BaseModel

app = FastAPI()
class input_forma(BaseModel):
    a:int
    b:int

@app.get("/")
def home():
    return {"message": "Hello Prerana! Welcome to FastAPI"}
@app.post("/")
def demo(data:input_forma):
    return{
        "ressult":data.a+data.b
    }