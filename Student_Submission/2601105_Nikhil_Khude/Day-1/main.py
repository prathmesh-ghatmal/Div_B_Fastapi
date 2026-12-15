from fastapi import FastAPI

app = FastAPI()

@app.get("/")
def home():
    return {"message": "Hello Nikhil! Welcome to FastAPI"}

@app.get("/health")
def health_check():
    return {"status": "healthy",}

@app.post("/greet")
def demo(a:int, b:int):
    return {"message": f"Hello! The sum of {a} and {b} is {a + b}"}