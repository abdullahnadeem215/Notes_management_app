from fastapi import FastAPI
from service.service import * 

app = FastAPI(title="Notes Management App")

@app.get("/all_notes")
def show_all():
    show_notes()


@app.get("/all_notes/{id}")
def show_byID(id):
    show_notes(id)


@app.post("/create_note")
def create_note(n_data:schema):
    add_note(n_data)

@app.put("/update_note")
def Update_note(n_data:schema,u_id:int):
    update_note(newdata=n_data,note_id=u_id)

@app.delete("/delete/{id}")
def del_note(id):
    delete_note(id)






