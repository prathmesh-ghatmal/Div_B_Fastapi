from fastapi import FastAPI
from fastapi.responses import FileResponse
from pathlib import Path

app = FastAPI()
folder = Path(__file__).parent

@app.get("/")
def home():
    return FileResponse(folder / "index.html")

@app.get("/script.js")
def script():
    return FileResponse(folder / "script.js")

@app.post("/calculate")
def calculate(a: float, b: float, op: str):
    if op == "add":
        return {"result": a + b}
    if op == "subtract":
        return {"result": a - b}
    if op == "multiply":
        return {"result": a * b}
    if op == "divide":
        return {"result": a / b if b != 0 else "Cannot divide by zero"}
    return {"result": "Invalid operation"}