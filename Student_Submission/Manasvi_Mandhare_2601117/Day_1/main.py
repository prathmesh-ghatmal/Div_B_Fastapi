from fastapi import FastAPI
app=FastAPI()

@app.get("/greet")
def test():
    return{
        "message":"server is running"
    }