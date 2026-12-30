from fastapi import FastAPI, Depends, HTTPException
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


@app.post("/notes",status_code=201)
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
@app.get("/notes/{note_id}")
def get_note(note_id: int, db: Session = Depends(get_db)):
    note = db.query(models.Note).filter(
        models.Note.id == note_id
    ).first()

    if note is None:
        raise HTTPException(status_code=404, detail="Note not found")

    return note
@app.put("/notes/{note_id}")
def update_note(note_id: int, title: str, content: str, db: Session = Depends(get_db)):
    note = db.query(models.Note).filter(models.Note.id == note_id).first()

    if note is None:
        raise HTTPException(status_code=404, detail="Note not found")
    note.title = title
    note.content = content

    db.commit()
    db.refresh(note)

    return note
@app.delete("/notes/{note_id}")
def delete_note(note_id: int, db: Session = Depends(get_db)):
    note = db.query(models.Note).filter(models.Note.id == note_id).first()

    if note is None:
        raise HTTPException(status_code=404, detail="Note not found")

    db.delete(note)
    db.commit()

    return {"message": "Note deleted successfully"}
@app.post("/ai/ask")
def ask_ai(request: QuestionRequest, db: Session = Depends(get_db)):

    try:
        response = requests.post(
            "http://127.0.0.1:11434/api/generate",
            json={
                "model": "llama3.2:1b",
                "prompt": request.question,
                "stream": False
            },
            timeout=300
        )
        response.raise_for_status()

    except requests.exceptions.RequestException:
        raise HTTPException(
            status_code=503,
            detail="Ollama is unavailable. Please start Ollama."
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
        "answer": answer,
        "created_at": new_chat.created_at
    }
@app.get("/ai/history")
def get_ai_history(db: Session = Depends(get_db)):
    history = db.query(models.ChatHistory).all()

    return [
        {
            "id": chat.id,
            "question": chat.question,
            "answer": chat.answer,
            "created_at": chat.created_at
        }
        for chat in history
    ]
