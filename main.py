from fastapi import FastAPI
from routers import user,auth,task
from models.user_model import Base
from database.connection import engine
from models import user_model
from models import task_model

Base.metadata.create_all(bind=engine)

app = FastAPI()

app.include_router(user.router)
app.include_router(auth.router)
app.include_router(task.router)

#uvicorn main:app --reload