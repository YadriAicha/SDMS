
from sqlalchemy import select
from sqlalchemy.orm import Session

from app.modules.destinataires.models import Destinataire


class DestinataireRepository:

    def __init__(self, db: Session):
        self.db = db

    # CREATE
    def create(self, destinataire: Destinataire) -> Destinataire:
        self.db.add(destinataire)
        self.db.flush()
        return destinataire

    # READ : par ID
    def get_by_id(self, destinataire_id: int) -> Destinataire | None:
        statement = select(Destinataire).where(
            Destinataire.id == destinataire_id
        )
        return self.db.scalar(statement)

    # READ : par email
    def get_by_email(self, email: str) -> Destinataire | None:
        statement = select(Destinataire).where(
            Destinataire.email == email
        )
        return self.db.scalar(statement)

    # READ : tous les destinataires
    def get_all(
        self,
        skip: int = 0,
        limit: int = 100
    ) -> list[Destinataire]:
        statement = (
            select(Destinataire)
            .order_by(Destinataire.id)
            .offset(skip)
            .limit(limit)
        )
        return list(self.db.scalars(statement).all())

    # Vérifier si un email existe
    def exists_by_email(self, email: str) -> bool:
        statement = select(Destinataire.id).where(
            Destinataire.email == email
        )
        return self.db.scalar(statement) is not None

    # UPDATE
    def update(self, destinataire: Destinataire) -> Destinataire:
        self.db.flush()
        return destinataire

    # DELETE
    def delete(self, destinataire: Destinataire) -> None:
        self.db.delete(destinataire)
        self.db.flush()
