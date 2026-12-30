from fastapi import FastAPI

student = [{"Tejas":64},
               {"Ram":67}]
app = FastAPI()
@app.get("/")
def home():
    return{"Message":"Hello how aare you"}

@app.get("/student")
def std():
    return student