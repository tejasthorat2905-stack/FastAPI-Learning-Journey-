from fastapi import FastAPI
from pydantic import BaseModel

class Adress(BaseModel):
    pin:int
    city:str
    state:str
    

class Student(BaseModel):
    name:str
    age:int
    adress:Adress

app = FastAPI()
@app.post("/student_details")
def student_details(student:Student):
    return student