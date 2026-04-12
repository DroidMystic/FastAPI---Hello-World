from fastapi import FastAPI
from pydantic import BaseModel
app = FastAPI()

class NoteItem(BaseModel):
    title: str
    description: str
notes = []

@app.post("/notes")
async def create_note(note: NoteItem):
    notes.append(note)
    return {"message": "Note added", "data": note}

@app.get("/notes")
async def get_notes():
    return notes

