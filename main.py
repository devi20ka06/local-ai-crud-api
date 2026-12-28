from fastapi import FastAPI, Depends
from pydantic import BaseModel
from sqlalchemy.orm import Session
import requests

from database import engine, Base, SessionLocal
import models

class QuestionRequest(BaseModel):
    question: str
app = FastAPI()

Base.metadata.create_all(bind=engine)


def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()


@app.get("/")
def home():
    return {"message": "My Internship Project"}


@app.post("/notes")
def create_note(title: str, content: str, db: Session = Depends(get_db)):
    new_note = models.Note(title=title, content=content)
    db.add(new_note)
    db.commit()
    db.refresh(new_note)
    return new_note

@app.get("/notes")
def get_notes(db: Session = Depends(get_db)):
    notes = db.query(models.Note).all()
    return notes
@app.put("/notes/{note_id}")
def update_note(note_id: int, title: str, content: str, db: Session = Depends(get_db)):
    note = db.query(models.Note).filter(models.Note.id == note_id).first()

    if note is None:
        return {"message": "Note not found"}

    note.title = title
    note.content = content

    db.commit()
    db.refresh(note)

    return note
@app.delete("/notes/{note_id}")
def delete_note(note_id: int, db: Session = Depends(get_db)):
    note = db.query(models.Note).filter(models.Note.id == note_id).first()

    if note is None:
        return {"message": "Note not found"}

    db.delete(note)
    db.commit()

    return {"message": "Note deleted successfully"}
@app.post("/ai/ask")
def ask_ai(request: QuestionRequest, db: Session = Depends(get_db)):

    response = requests.post(
        "http://127.0.0.1:11434/api/generate",
        json={
            "model": "llama3.2:1b",
            "prompt": request.question,
            "stream": False
        }
    )

    answer = response.json()["response"]

    new_chat = models.ChatHistory(
        question=request.question,
        answer=answer
    )

    db.add(new_chat)
    db.commit()
    db.refresh(new_chat)

    return {
        "question": request.question,
        "answer": answer
    }