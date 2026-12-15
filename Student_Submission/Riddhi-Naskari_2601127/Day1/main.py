from fastapi import FastAPI

app=FastAPI()                   #obj created to act as a server throughout backend
@app.get("/greet")                   #API endpoint

def test():
    return {
        "Message":"Server is running"
    }


@app.get("/health")
def health_check():
    return {
        "Message": "Server is healthy"
    }

@app.post ("/greet")
def demo(a:int,b:int):
    return{
        "result":a+b
    }