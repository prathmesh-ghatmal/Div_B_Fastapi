from fastapi import FastAPI

app=FastAPI()

@app.get("/")
def test():
  return{"message":"Server is running"}

@app.get("/checkPoint")
def test():
  return{"message":"Server is healthy"}

@app.post("/math")
def demo(a:int,b:int):
  return{"res":a+b}