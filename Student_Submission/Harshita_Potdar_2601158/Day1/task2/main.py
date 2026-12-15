from fastapi import FastAPI

app = FastAPI()


@app.get("/greet")
def test():
    return {
        "message": "server is running"
    }

@app.post("/addition")
def demo(a: int, b: int):
    return {
        "result": a + b
    }

@app.post("/subtraction")
def demo(a: int, b: int):
    return {
        "result": a - b
    }

@app.post("/multiplication")
def demo(a: int, b: int):
    return {
        "result": a * b
    }

@app.post("/division")
def demo(a: int, b: int):
    if a == 0:
        return {
            "cannot divide by zero"
        }
    else:
        return {
            "result": a / b
        }