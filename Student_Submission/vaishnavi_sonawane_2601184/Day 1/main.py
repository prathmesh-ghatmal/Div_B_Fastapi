from fastapi import FastAPI
from pydantic import BaseModel
from fastapi.middleware.cors import CORSMiddleware

app = FastAPI()

# Add CORS middleware
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_methods=["*"],
    allow_headers=["*"],
)    

class Input_format(BaseModel):
    a:int
    b:int

@app.get("/")
def test():
    return {
        "message": "Server is running"
    }

@app.get("/health")
def test():
    return {
        "message": "Health is okay"
    }

@app.post("/greet")    
def demo(data:Input_format):
    return{
        "result": data.a + data.b
    }



    #  same for addition, substraction, multiplication and division, just change the operation in the return statement
