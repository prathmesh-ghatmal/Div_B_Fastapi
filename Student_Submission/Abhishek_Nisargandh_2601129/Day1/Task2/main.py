from fastapi import FastAPI

app=FastAPI()

@app.post("/add")
def add(a:int,b:int):
	return{
		"Addition":a+b
	}

@app.post("/sub")
def sub(a:int,b:int):
	return{
		"Subtraction":a-b
	}

@app.post("/mul")
def mul(a:int,b:int):
	return{
		"Multiplication":a*b
	}

@app.post("/div")
def div(a:int,b:int):
	if b==0:
		return{"Error":"Cannot Divide Zero"}
	else:
		return{
			"Divison":a/b
		}