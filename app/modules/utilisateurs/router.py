from typing import Literal

from fastapi import APIRouter, Depends
from fastapi.security import OAuth2PasswordRequestForm
from pydantic import BaseModel

from sqlalchemy.orm import Session

from app.core.database import get_db
from app.core.security import require_role
from app.modules.utilisateurs.service import AuthService
from app.modules.utilisateurs.schema import (
    UserCreate,
    UserResponse,
    TokenResponse
)


router = APIRouter()


# Schéma utilisé par le gestionnaire pour créer les comptes
class AdminUserCreate(UserCreate):
    role: Literal["GESTIONNAIRE", "LIVREUR", "CLIENT"]


# Connexion
@router.post("/login", response_model=TokenResponse)
def login(
    form_data: OAuth2PasswordRequestForm = Depends(),
    db: Session = Depends(get_db)
):
    service = AuthService(db)

    return service.login(
        email=form_data.username,
        password=form_data.password
    )


# Créer un utilisateur (gestionnaire uniquement)
@router.post("/users", response_model=UserResponse)
def create_user(
    data: AdminUserCreate,
    db: Session = Depends(get_db),
    current_user=Depends(require_role(["GESTIONNAIRE"]))
):
    service = AuthService(db)

    return service.create_user(
        data=data,
        role=data.role
    )


# Vérifier l'utilisateur connecté
@router.get("/me", response_model=UserResponse)
def get_me(
    current_user=Depends(require_role([
        "GESTIONNAIRE", "LIVREUR", "CLIENT"
    ]))
):
    return current_user