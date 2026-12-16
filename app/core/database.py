
from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker, DeclarativeBase

from app.core.config import settings


# 1. Craation du moteur de connexion
engine = create_engine(
    settings.DATABASE_URL,
    echo=True
)


# 2. Création de la fabrique de sessions
SessionLocal = sessionmaker(
    autocommit=False,
    autoflush=False,
    bind=engine
)


# 3. Classe de base des modèles
class Base(DeclarativeBase):
    pass


# 4. Dépendance pour obtenir une session
def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()
