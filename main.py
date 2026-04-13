from fastapi import FastAPI, HTTPException
from pydantic import BaseModel

app = FastAPI()


class NoteItem(BaseModel):
    title: str
    description: str


class NoteItemWithID(BaseModel):
    id: int = 0
    title: str
    description: str


notes = []
note_id_counter = 0


@app.post("/notes")
async def create_note(note: NoteItem):
    global note_id_counter
    new_note = NoteItemWithID(
        id=note_id_counter,
        title=note.title,
        description=note.description
    )
    notes.append(new_note)
    note_id_counter += 1
    return new_note


@app.get("/notes")
async def get_notes():
    return notes


@app.get("/notes/{note_id}")
async def get_note(note_id: int):
    for note in notes:
        if note.id == note_id:
            return note
    raise HTTPException(status_code=404, detail="Note not found")