
from sqlalchemy import select
from sqlalchemy.orm import Session

from app.modules.clients.models import ClientExpediteur


class ClientExpediteurRepository:

    def __init__(self, db: Session):
        self.db = db

    # CREATE
    def create(self, client: ClientExpediteur) -> ClientExpediteur:
        self.db.add(client)
        self.db.flush()
        return client

    # READ : par ID
    def get_by_id(self, client_id: int) -> ClientExpediteur | None:
        statement = select(ClientExpediteur).where(
            ClientExpediteur.id == client_id
        )
        return self.db.scalar(statement)

    # READ : par email
    def get_by_email(self, email: str) -> ClientExpediteur | None:
        statement = select(ClientExpediteur).where(
            ClientExpediteur.email == email
        )
        return self.db.scalar(statement)

    # READ : tous les clients
    def get_all(
        self,
        skip: int = 0,
        limit: int = 100
    ) -> list[ClientExpediteur]:
        statement = (
            select(ClientExpediteur)
            .order_by(ClientExpediteur.id)
            .offset(skip)
            .limit(limit)
        )
        return list(self.db.scalars(statement).all())

    # Vérifier si un email existe
    def exists_by_email(self, email: str) -> bool:
        statement = select(ClientExpediteur.id).where(
            ClientExpediteur.email == email
        )
        return self.db.scalar(statement) is not None

    # UPDATE
    def update(self, client: ClientExpediteur) -> ClientExpediteur:
        self.db.flush()
        return client

    # DELETE
    def delete(self, client: ClientExpediteur) -> None:
        self.db.delete(client)
        self.db.flush()
