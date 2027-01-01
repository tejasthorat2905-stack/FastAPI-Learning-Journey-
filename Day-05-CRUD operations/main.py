from fastapi import FastAPI
from pydantic import BaseModel
app = FastAPI()
li = []
class Todo(BaseModel):
    name:str
    age:int
    salary:int
    
@app.post("/todo")
def todo_i(todo:Todo):
    li.append(todo)

@app.get("/todo_1")
def todo_p():
    return li

@app.put("/todo_2/{name}")
def todo_pu(name: str, todo: Todo):

    for index, value in enumerate(li):

        if value.name == name:

            li[index] = todo

            return {
                "message": "Todo updated successfully",
                "updated_data": todo
            }

@app.delete("/todo_2/{name}")
def delete_name(name:str):
    for index, value in enumerate(li):
        if value.name == name:
            li.pop(index)
