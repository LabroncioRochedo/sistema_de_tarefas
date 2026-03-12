from sqlalchemy import Column,String,Integer,Boolean,DateTime,ForeignKey
from sqlalchemy.orm import relationship
from database.connection import Base
import datetime

class Task(Base):

    __tablename__ = "tasks"

    id = Column(Integer, primary_key=True)
    usuario_id = Column(Integer, ForeignKey("usuarios.id"))
    titulo = Column(String)
    conteudo = Column(String)
    estado = Column(Boolean)
    criado_em = Column(DateTime, default=datetime.datetime.utcnow)

    usuario = relationship("Usuario", back_populates="tarefas")

    