from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session

from database.connection import get_db
from models.task_model import Task
from schemas.task_shemas import TaskCreat,TaskUpdate,TaskDelete
from security.securityComands import checar_token,get_current_user

router = APIRouter(prefix="/tarefas",dependencies=[Depends(checar_token)])

@router.get("/")
async def ver_task(db: Session = Depends(get_db),user_id: int = Depends(get_current_user)):

    lista_tasks = db.query(Task).filter(Task.usuario_id == user_id).all()

    if not lista_tasks:
        return {"msg":"nenhuma tarefa"}
    
    return lista_tasks

@router.post("/")
async def criar_task(task: TaskCreat, db: Session = Depends(get_db),user_id: int = Depends(get_current_user)):

    estado = False

    nova_task = Task(
        usuario_id=user_id,
        titulo=task.titulo,
        conteudo=task.conteudo,
        estado=estado
    )

    db.add(nova_task)
    db.commit()

    return {"msg":"tarefa criada"}

@router.put("/")
async def atualizar_task(task: TaskUpdate, db: Session = Depends(get_db),user_id: int = Depends(get_current_user)):

    task_db = db.query(Task).filter(Task.usuario_id == user_id, Task.id == task.id).first()

    task_db.titulo = task.titulo
    task_db.conteudo = task.conteudo
    task_db.estado = task.estado
    db.commit()

    return {"msg":"tarefa atualizada"}

@router.delete("/")
async def deletar_task(task: TaskDelete,db: Session = Depends(get_db),user_id: int = Depends(get_current_user)):

    task_deletar = db.query(Task).filter(Task.usuario_id == user_id,Task.id == task.id).first()
    db.delete(task_deletar)
    db.commit()

    return {"msg":"tarefa deletada"}
