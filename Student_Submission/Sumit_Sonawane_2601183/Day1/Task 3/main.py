from fastapi import FastAPI
from pydantic import BaseModel
from fastapi.middleware.cors import CORSMiddleware
app = FastAPI()
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_methods=["*"],
    allow_headers=["*"]
)
class input__format(BaseModel):
    a:int
    b:int

@app.get("/")
def test():
    return{
        "message" : "Server is running"
    }
        
@app.post("/add")
def test2(data:input__format):
    return{
        "Result":data.a+data.b
    }
    
@app.post("/sub")
def test2(data:input__format):
    return{
        "Result":data.a-data.b
    }
@app.post("/mul")
def test2(data:input__format):
    return{
        "Result":data.a*data.b
    }
@app.post("/div")
def test2(data:input__format):
    try:
        if data.b == 0:
            return{
                "Result":"Not Divisible by Zero"
            }
        else:
            return{
                "Result":data.a/data.b
            }
    except Exception as e:
        print("An error occurred:", e)
        

# user = "sam123"
# pass1 = "sumya"
# @app.get("/login")
# def test2(username,password):
#     if username == user and password == pass1:
#         return{
#             "Message":"Login Sucess"
#         }
#     else:
#         return{
#                     "Message":"Invalid Credentials "
#             }