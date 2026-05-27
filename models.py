from sqlalchemy import Integer,String,Column,ForeignKey,Boolean
from sqlalchemy.orm import relationship
from database import Base
class Users(Base):
    __tablename__ = "users"
    id = Column(Integer,primary_key=True)
    email = Column(String)
    hashed_password = Column(String)
    notes = relationship("Notes",back_populates="user")
class Notes(Base):
    __tablename__ = "notes"
    id = Column(Integer,primary_key=True)
    title = Column(String)
    content = Column(String)
    completed = Column(Boolean,default=False)
    owner_id = Column(Integer,ForeignKey("users.id"))
    user = relationship("Users",back_populates="notes")
