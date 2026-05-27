from fastapi import APIRouter
router = APIRouter(prefix="/note",tags=["Note"])
from fastapi import Depends,HTTPException
from sqlalchemy.orm import Session
from schemas import Note,Note_Response,Update_note
from models import Notes
from database import get_db
from auth import get_current_user
@router.post("/notes",status_code=201)
def create_notes(note:Note,db:Session=Depends(get_db),current_user = Depends(get_current_user)):
    notes_data = Notes(
        title = note.title,
        content = note.content,
        owner_id = current_user.id
    )
    db.add(notes_data)
    db.commit()
    db.refresh(notes_data)
    return notes_data
@router.get("/notes/{note_id}")
def get_note(note_id:int,db:Session=Depends(get_db),current_user=Depends(get_current_user)):
    note = db.query(Notes).filter(Notes.id == note_id,Notes.owner_id == current_user.id).first()
    if not note:
        raise HTTPException(status_code=401,detail="note not found")
    return note
@router.get("/notes",response_model=list[Note_Response])
def all_notes(db:Session=Depends(get_db),current_user = Depends(get_current_user)):
    user_notes = db.query(Notes).filter(Notes.owner_id == current_user.id).all()
    if not user_notes:
        raise HTTPException(status_code=401,detail="user notes not found")
    return user_notes
@router.put("/notes/{note_id}")
def note_update(update:Update_note,note_id:int,db:Session=Depends(get_db),current_user=Depends(get_current_user)):
    note = db.query(Notes).filter(Notes.id == note_id,Notes.owner_id == current_user.id).first()
    if not note:
        raise HTTPException(status_code=401,detail="note not found")
    if update.title is not None:
        note.title = update.title
    db.commit()
    db.refresh(note)
    return note
@router.delete("/notes/{note_id}")
def delete_note(note_id:int,db:Session=Depends(get_db),current_user=Depends(get_current_user)):
    note = db.query(Notes).filter(Notes.id == note_id,Notes.owner_id == current_user.id).first()
    if not note:
        raise HTTPException(status_code=401,detail="not found note")
    db.delete(note)
    db.commit()
    return {"success":"note deleted"}
