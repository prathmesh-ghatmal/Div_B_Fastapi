from fastapi import FastAPI
app=FastAPI()
@app.post("/add")
def demo(a:int,b:int):
    return{

        "result":a+b
    }

@app.post("/sub")
def demo1(a:int,b:int):
    return{
        "result":a-b
    }
@app.post("/mul")
def demo2(a:int,b:int):
    return{
        "result":a*b
    }
@app.post("/divide")
def demo3(a:int,b:int):
    if b==0:
        return{"No divide by 0"}
    else:
        return{
            "result":a/b
    }