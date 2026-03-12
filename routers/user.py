from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session

from database.connection import get_db
from models.user_model import Usuario
from schemas.user_shemas import UsuarioCreat
from security.securityComands import criar_hash_senha

router = APIRouter()

@router.post("/criar")
async def criarUsuario(usuario: UsuarioCreat, db: Session = Depends(get_db)):

    senha_hash = criar_hash_senha(usuario.senha)

    try:
        novo_usuario = Usuario(
            nome=usuario.nome,
            senha=senha_hash
        )

        db.add(novo_usuario)
        db.commit()
    except:
        return {"msg":"usuario ja existe"}

    return {"msg": "usuario criado"}