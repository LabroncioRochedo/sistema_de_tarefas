from sqlalchemy import Column,String,Integer
from sqlalchemy.orm import relationship
from database.connection import Base

class Usuario(Base):

    __tablename__ = "usuarios"

    id = Column(Integer, primary_key=True)
    nome = Column(String, unique=True)
    senha = Column(String)

    tarefas = relationship("Task", back_populates="usuario")