from fastapi import FastAPI
from pydantic import BaseModel
from fastapi.middleware.cors import CORSMiddleware


app=FastAPI()
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_methods=["*"],
    allow_headers=["*"]
)

class input_format(BaseModel):
	a:int
	b:int

@app.post("/add")
def add(data:input_format):
	return{
		"Addition":data.a+data.b
	}

@app.post("/sub")
def sub(data:input_format):
	return{
		"Subtraction":data.a-data.b
	}

@app.post("/mul")
def mul(data:input_format):
	return{
		"Multiplication":data.a*data.b
	}

@app.post("/div")
def div(data:input_format):
	if data.b==0:
		return{"Error":"Cannot Divide Zero"}
	else:
		return{
			"Divison":data.a/data.b
		}