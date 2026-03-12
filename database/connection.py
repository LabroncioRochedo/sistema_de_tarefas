from sqlalchemy import  create_engine
from sqlalchemy.orm import sessionmaker,declarative_base

banco_url = "postgresql://postgres:labroncio75@localhost:5432/gerenciadorDeTarefas"

engine = create_engine(banco_url)

SessionLocal = sessionmaker(bind=engine)

def get_db():

    db = SessionLocal()

    try:
        yield db
    finally:
        db.close()

Base = declarative_base()

