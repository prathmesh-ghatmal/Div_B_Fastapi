from fastapi import FastAPI


app=FastAPI()

@app.get("/greet")
def test():
        return {
                "message":"Server is running"
        }
        
@app.get("/helth")
def helth_check():
        return{
                "message":"health is fine"
        }
        
@app.post("/greet")
# def post_check():
#         return{
#                 "message":"Post methods"
#         }

def demo(a:int,b:int):
        return{
                "result":a+b
        }
        
# @app.get("/greet")
