from sqlalchemy.orm import Session

from app.modules.utilisateurs.model import Utilisateur


class UserRepository:

    def __init__(self, db: Session):
        self.db = db

    def get_by_email(self, email: str):
        return (
            self.db.query(Utilisateur)
            .filter(Utilisateur.email == email)
            .first()
        )

    def get_by_id(self, user_id: int):
        return self.db.get(Utilisateur, user_id)

    def create(self, user: Utilisateur):
        self.db.add(user)
        self.db.commit()
        self.db.refresh(user)
        return user