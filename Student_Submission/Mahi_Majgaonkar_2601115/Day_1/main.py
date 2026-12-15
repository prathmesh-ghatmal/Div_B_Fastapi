from fastapi import FastAPI

app=FastAPI()

@app.get("/") #endpoint

def test():
    return{"message":"Server is running"}

@app.get("/health") #endpoint

def test():
    return{"message":"Server is healthy"}

@app.post("/health")  #used when sending something to backend

def demo(a:int,b:int):
    return{"result":a+b}