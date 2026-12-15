from fastapi import FastAPI

#HTTP Server
app=FastAPI()

#API Endpoint
@app.get("/greet")
def test():
	return { 
			"meassage":"server is running"
		}

#Health check API
@app.get("/health")
def demo():
	return{
		"message":"health is fine"
	}

@app.post("/greet")
def demo(a:int,b:int):
	return{
		"result":a+b
	}

