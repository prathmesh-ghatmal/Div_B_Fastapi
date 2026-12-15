from fastapi import FastAPI  # pyright: ignore[reportMissingImports]

app = FastAPI()

@app.get("/")

def test():
    return{
        "message" : "server is running"
    }

# Health Check API
@app.get("/health")
def health_check():
    return {
        "message": "Server is healthy"
    }

@app.post("/greet")
def greet(name: str):
    return {
        "message": f"Hello {name}, welcome to FastAPI!"
    }


@app.post("/add")
def demo(a: int, b: int):
    return {
        "result": a + b
    }

