from fastapi import FastAPI

app = FastAPI()

@app.get("/health")
def test():
    return {
        "message": "server is healthy"
    }
