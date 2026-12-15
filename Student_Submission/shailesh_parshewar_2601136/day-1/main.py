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
def post_greet():
    return {"message": "post greet"}