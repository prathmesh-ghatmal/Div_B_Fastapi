from fastapi import FastAPI


app=FastAPI()

@app.get("/greets")
def test():
        return {
                "message":"Server is running"
        }
        
@app.post("/add")
def add(a:int,b:int):
        return{
                "result":a+b
        }
        
@app.post("/sub")
def sub(a:int,b:int):
        return{
                "result":a-b
        }
        
@app.post("/mul")
def mul(a:int,b:int):
        return{
                "result":a*b
        }
        
@app.post("/div")
def div(a:int,b:int):
        return{
                "result":a/b
        }

