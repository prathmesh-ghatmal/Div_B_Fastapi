from fastapi import FastAPI


app = FastAPI()

@app.get("/")
def root():
    return {
        "message": "server is running"
    }


@app.get("/health")
def health():
    return {
        "message": "ok"
    }

@app.get("/greet")
def get_greet():
    return {"message": "get greet"}

@app.post("/greet")
def post_greet(a: int,b: int): # by default every parameter is passed as string so we have to type it to int
    return {"message": "post greet", "data": a + b}