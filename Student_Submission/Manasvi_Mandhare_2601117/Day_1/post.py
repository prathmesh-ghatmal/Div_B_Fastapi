from fastapi import FastAPI

app = FastAPI()

@app.post("/post")
def demo(a: int, b: int):
    return {
        "result": a + b
    }