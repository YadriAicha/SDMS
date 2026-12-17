
from sqlalchemy import select
from sqlalchemy.orm import Session

from app.modules.colis.models import Colis


class ColisRepository:

    def __init__(self, db: Session):
        self.db = db

    # CREATE
    def create(self, colis: Colis) -> Colis:
        self.db.add(colis)
        self.db.flush()
        return colis

    # READ : par ID
    def get_by_id(self, colis_id: int) -> Colis | None:
        statement = select(Colis).where(
            Colis.id == colis_id
        )
        return self.db.scalar(statement)

    # READ : par numéro de suivi
    def get_by_numero_suivi(self, numero_suivi: str) -> Colis | None:
        statement = select(Colis).where(
            Colis.numero_suivi == numero_suivi
        )
        return self.db.scalar(statement)

    # READ : colis d'un client expéditeur
    def get_by_client(self, client_id: int) -> list[Colis]:
        statement = (
            select(Colis)
            .where(Colis.id_client_expediteur == client_id)
            .order_by(Colis.date_creation.desc())
        )
        return list(self.db.scalars(statement).all())

    # READ : colis d'un destinataire
    def get_by_destinataire(self, destinataire_id: int) -> list[Colis]:
        statement = (
            select(Colis)
            .where(Colis.id_destinataire == destinataire_id)
            .order_by(Colis.date_creation.desc())
        )
        return list(self.db.scalars(statement).all())

    # READ : colis d'une zone
    def get_by_zone(self, zone_id: int) -> list[Colis]:
        statement = (
            select(Colis)
            .where(Colis.id_zone == zone_id)
            .order_by(Colis.date_creation.desc())
        )
        return list(self.db.scalars(statement).all())

    # READ : colis affectés à un livreur
    def get_by_livreur(self, livreur_id: int) -> list[Colis]:
        statement = (
            select(Colis)
            .where(Colis.id_livreur == livreur_id)
            .order_by(Colis.date_creation.desc())
        )
        return list(self.db.scalars(statement).all())

    # READ : tous les colis
    def get_all(
        self,
        skip: int = 0,
        limit: int = 100
    ) -> list[Colis]:
        statement = (
            select(Colis)
            .order_by(Colis.date_creation.desc())
            .offset(skip)
            .limit(limit)
        )
        return list(self.db.scalars(statement).all())

    # UPDATE
    def update(self, colis: Colis) -> Colis:
        self.db.flush()
        return colis

    # DELETE
    def delete(self, colis: Colis) -> None:
        self.db.delete(colis)
        self.db.flush()
