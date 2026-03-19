from sqlalchemy.orm import DeclarativeBase
from sqlalchemy import Column, Integer, String

class Base(DeclarativeBase):
    pass

class File(Base):
    __tablename__ = "files"

    id = Column(Integer, primary_key=True)
    path = Column(String)
