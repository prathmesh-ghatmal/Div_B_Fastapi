from fastapi import FastAPI
 
app = FastAPI()
@app.get("/greet")
def test():
    return {
        "message":"server is running"
    }

@app.get("/health-check")
def healthCheck():
    return {
        "message":"Health is Fine."
    }

@app.post("/greet")
def test():
    return{
        "response":"Server is running with Post method"
    }