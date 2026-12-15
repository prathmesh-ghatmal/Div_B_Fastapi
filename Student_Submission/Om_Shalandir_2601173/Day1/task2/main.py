from fastapi import FastAPI
app=FastAPI()

@app.post("/add")
def text(a:int,b:int):
    return{
        "result":a+b
    }

@app.post("/multi")
def text(a:int,b:int):
    return{
        "result":a*b
    }

@app.post("/sub")
def text(a:int,b:int):
    return{
        "result":a-b
    }

@app.post("/div")
def text(a:int,b:int):

    try:
    
      return{
        "result":a//b
       }
    except:
        return{
            "result":"ZeroDivisionError"
        }