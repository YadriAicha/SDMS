from fastapi import HTTPException, status
from sqlalchemy.orm import Session

from app.modules.utilisateurs.model import Utilisateur
from app.modules.utilisateurs.repository import UserRepository
from app.modules.utilisateurs.schema import UserCreate
from app.core.security import hash_password, verify_password, create_access_token


class AuthService:

    def __init__(self, db: Session):
        self.repository = UserRepository(db)

    # Créer un utilisateur
    def create_user(self, data: UserCreate, role: str):
        existing_user = self.repository.get_by_email(data.email)

        if existing_user:
            raise HTTPException(
                status_code=status.HTTP_409_CONFLICT,
                detail="Cet email existe déjà."
            )

        user = Utilisateur(
            email=data.email,
            password_hash=hash_password(data.password),
            role=role
        )

        return self.repository.create(user)

    # Connecter un utilisateur
    def login(self, email: str, password: str):
        user = self.repository.get_by_email(email)

        if user is None or not verify_password(
            password,
            user.password_hash
        ):
            raise HTTPException(
                status_code=status.HTTP_401_UNAUTHORIZED,
                detail="Email ou mot de passe incorrect.",
                headers={"WWW-Authenticate": "Bearer"}
            )

        token = create_access_token(
            user_id=user.id,
            role=user.role
        )

        return {
            "access_token": token,
            "token_type": "bearer"
        }