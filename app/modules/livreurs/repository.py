
from sqlalchemy import select
from sqlalchemy.orm import Session

from app.modules.livreurs.models import Livreur


class LivreurRepository:

    def __init__(self, db: Session):
        self.db = db

    # CREATE
    def create(self, livreur: Livreur) -> Livreur:
        self.db.add(livreur)
        self.db.flush()
        return livreur

    # READ : par ID
    def get_by_id(self, livreur_id: int) -> Livreur | None:
        statement = select(Livreur).where(
            Livreur.id == livreur_id
        )
        return self.db.scalar(statement)

    # READ : par zone
    def get_by_zone(self, zone_id: int) -> list[Livreur]:
        statement = (
            select(Livreur)
            .where(Livreur.id_zone == zone_id)
            .order_by(Livreur.id)
        )
        return list(self.db.scalars(statement).all())

    # READ : tous les livreurs
    def get_all(
        self,
        skip: int = 0,
        limit: int = 100
    ) -> list[Livreur]:
        statement = (
            select(Livreur)
            .order_by(Livreur.id)
            .offset(skip)
            .limit(limit)
        )
        return list(self.db.scalars(statement).all())

    # UPDATE
    def update(self, livreur: Livreur) -> Livreur:
        self.db.flush()
        return livreur

    # DELETE
    def delete(self, livreur: Livreur) -> None:
        self.db.delete(livreur)
        self.db.flush()
