from fastapi import FastAPI


app = FastAPI()


@app.get("/greet")
def test():
    return {"message":"Server is running"}


@app.get("/health")
def health():
    return {"message": "Server is healthy"}

@app.post("/greet")
def create_health(a: int,b: int):
        return {"result": a+b}


