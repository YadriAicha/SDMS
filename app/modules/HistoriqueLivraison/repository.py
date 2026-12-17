
from sqlalchemy import select
from sqlalchemy.orm import Session

from app.modules.HistoriqueLivraison.models import HistoriqueLivraison


class HistoriqueLivraisonRepository:

    def __init__(self, db: Session):
        self.db = db

    # CREATE
    def create(
        self,
        historique: HistoriqueLivraison
    ) -> HistoriqueLivraison:
        self.db.add(historique)
        self.db.flush()
        return historique

    # READ : par ID
    def get_by_id(
        self,
        historique_id: int
    ) -> HistoriqueLivraison | None:
        statement = select(HistoriqueLivraison).where(
            HistoriqueLivraison.id == historique_id
        )
        return self.db.scalar(statement)

    # READ : historique d'un colis
    def get_by_colis(
        self,
        colis_id: int
    ) -> list[HistoriqueLivraison]:
        statement = (
            select(HistoriqueLivraison)
            .where(HistoriqueLivraison.id_colis == colis_id)
            .order_by(HistoriqueLivraison.date_changement)
        )
        return list(self.db.scalars(statement).all())
