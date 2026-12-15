from fastapi import FastAPI

app = FastAPI()

@app.get("/")
def home():
    return {"message": "Hello World"}

@app.get("/greet")
def test():
    return {"message": "Whatsapp"}
@app.post("/greet")
def test(a:int,b:int):
    return {"result ":int(a)+int(b)}