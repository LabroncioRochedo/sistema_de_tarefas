from pydantic import BaseModel

class TaskCreat(BaseModel):

    titulo: str
    conteudo: str

class TaskUpdate(BaseModel):

    id: int
    titulo: str
    conteudo: str
    estado: bool

class TaskDelete(BaseModel):

    id: int
