from pydantic import BaseModel
from typing import Optional
class User(BaseModel):
    email:str
    password:str
class Note(BaseModel):
    title:str
    content:str
class Update_note(BaseModel):
    title:Optional[str]=None
class Note_Response(BaseModel):
    id:int
    title:str
    content:str
    owner_id:int
    class Config:
        from_attributes = True
