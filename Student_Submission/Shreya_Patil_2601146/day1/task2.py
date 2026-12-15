@app.get("/add")
def add(a:int,b:int):
    return{
        "addition result":a+b
    }

@app.get("/sub")
def sub(a:int,b:int):
    return{
        "substraction result":a-b
    }

@app.get("/mul")
def mul(a:int,b:int):
    return{
        "multiplication result":a*b
    }

@app.get("/div")
def div(a:int,b:int):
    return{
        "Division result":a/b
    }

