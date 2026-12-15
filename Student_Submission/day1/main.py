from fastapi import FastAPI
app=FastAPI()
@app.get("/")
def test():
    return {"message":"sever is running"}
@app.get("/health")
def health():
    return{"mesage":"sever is healthy"}
@app.post("/health")
def create_health(a:int,b:int):
    return{"result":a+b}