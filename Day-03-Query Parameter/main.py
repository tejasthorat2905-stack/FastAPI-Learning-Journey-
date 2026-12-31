from fastapi import FastAPI

app = FastAPI()

@app.post("/source")
def source(name:str,age:int):
    return{
        "name":name,
        "age":age
    }

