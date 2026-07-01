from schema.schema import schema
from data.database import notes


##Show All notes
def show_notes():
        all_notes = dict(notes)
        return all_notes


##Add Notes-Function
def add_note(data:schema):
    notes.append(data)
    return {
        "status":"Note successfully created..."
    }

##Read Notes
def search_note(note_id:int):
    for note in notes:
        if note.n_id == note_id:
            return note
    return {
        "error":"Could not find notes for this ID..."
    }

#Delete Note
def delete_note(note_id:int):
    for index,note in notes:
        if note.n_id==note_id:
            return {
                "status":f"{note} successfully deleted..."
            }
            note.pop(index)
            
    return {
        "error":"Could not find notes for this ID..."
    }

##Update Notes
def update_note(newdata:schema,note_id:int):
    for index,note in notes:
        if note.n_id == note_id:
            notes[index]= newdata
            return {
                "status":f"{note} successfully Updated..."
            }
    return{
        "error":"Could not find notes for this ID..."
    }
