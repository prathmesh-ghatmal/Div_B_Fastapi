from fastapi import FastAPI

app = FastAPI()

@app.get("/")
def test():
    return{
        "message" : "Server is running"
    }
        
@app.post("/add")
def test2(a:int,b:int):
    return{
        "Addition":a+b
    }
@app.post("/sub")
def test2(a:int,b:int):
    return{
        "Substraction":a-b
    }
@app.post("/mul")
def test2(a:int,b:int):
    return{
        "Multiplication":a*b
    }
@app.post("/div")
def test2(a:int,b:int):
    try:
        if b == 0:
            return{
                "Not Divisible by Zero"
            }
        else:
            return{
                "Division":a/b
            }
    except Exception as e:
        print("An error occurred:", e)
        

user = "Vaishnavi_sonawane"
pass1 = "vaishnavi"
@app.get("/login")
def test2(username,password):
    if username == user and password == pass1:
        return{
            "Message":"Login Sucess"
        }
    else:
        return{
                    "Message":"Invalid Credentials "
            }