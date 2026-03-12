from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session

from database.connection import get_db
from models.user_model import Usuario
from schemas.user_shemas import UsuarioCreat
from security.securityComands import gerar_acess_token,gerar_refresh_token,verificar_hash_senha,checar_token

router = APIRouter()

@router.post("/login")
async def criarUsuario(usuario: UsuarioCreat, db: Session = Depends(get_db)):

    dados = db.query(Usuario).filter(Usuario.nome == usuario.nome).first()

    if not dados:
        return {"msg":"usuario nao encontrado"}

    if not verificar_hash_senha(usuario.senha,dados.senha):
        return {"msg":"senha incorreta"}
    
    acess_token = gerar_acess_token(dados.id)
    refresh_token = gerar_refresh_token(dados.id)


    return {"acess_token": acess_token,"refresh_token":refresh_token}

@router.post("/refresh")
async def gerar_novo_acess_token(token: str):

    dados = checar_token(token)
    user_id = dados["user_id"]
    token = gerar_acess_token(user_id)

    return {"acess_token": token}
