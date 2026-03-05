from fastapi import FastAPI,HTTPException
from pydantic import BaseModel

app=FastAPI()

class Note(BaseModel):
    title:str
    content:str

notes={}
note_id=0

@app.post("/notes")
def create_note(note:Note):
    global note_id
    note_id+=1
    notes[note_id]=note
    return{"id":note_id ,"note":note}

@app.get("/notes/{note_id}")
def get_note(note_id: int):
    if note_id not in notes :
        raise HTTPException(status_code=404,detail="Note not found")
    return {"id": note_id , "note": notes[note_id]}

