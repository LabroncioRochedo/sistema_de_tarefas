from pydantic import BaseModel

class UsuarioCreat(BaseModel):

    nome: str
    senha: str