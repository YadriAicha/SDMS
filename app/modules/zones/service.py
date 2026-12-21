
from sqlalchemy.orm import Session

from app.modules.zones.repository import ZoneRepository
from app.modules.zones.schemas import (
    ZoneCreate,
    ZoneUpdate,
    ZoneResponse
)
from app.modules.zones.mapper import (
    zone_create_to_model,
    zone_update_to_model,
    zone_model_to_response
)
from app.core.exceptions import (
    NotFoundException,
    ConflictException,
)


class ZoneService:

    def __init__(self, db: Session):
        self.repository = ZoneRepository(db)
        self.db = db

    # CREATE
    def create_zone(self, data: ZoneCreate) -> ZoneResponse:

        # Vérifier si le code postal existe déjà
        existing_zone = self.repository.get_by_code_postal(
            data.code_postal
        )

        if existing_zone:
            raise ConflictException(
                "Une zone avec ce code postal existe déjà."
            )

        # Transformer le schéma en modèle SQLAlchemy
        zone = zone_create_to_model(data)

        # Enregistrer la zone
        zone = self.repository.create(zone)

        # Valider la transaction
        self.db.commit()

        # Actualiser les données
        self.db.refresh(zone)

        # Transformer le modèle en réponse
        return zone_model_to_response(zone)

    # READ : récupérer une zone par ID
    def get_zone_by_id(self, zone_id: int) -> ZoneResponse:

        zone = self.repository.get_by_id(zone_id)

        if not zone:
            raise NotFoundException(
                f"Zone avec l'ID {zone_id} introuvable."
            )

        return zone_model_to_response(zone)

    # READ : récupérer toutes les zones
    def get_all_zones(
        self,
        skip: int = 0,
        limit: int = 100
    ) -> list[ZoneResponse]:

        zones = self.repository.get_all_zone(
            skip=skip,
            limit=limit
        )

        return [
            zone_model_to_response(zone)
            for zone in zones
        ]

    # UPDATE
    def update_zone(
        self,
        zone_id: int,
        data: ZoneUpdate
    ) -> ZoneResponse:

        zone = self.repository.get_by_id(zone_id)

        if not zone:
            raise NotFoundException(
                f"Zone avec l'ID {zone_id} introuvable."
            )

        # Vérifier l'unicité du code postal
        if data.code_postal is not None:
            existing_zone = self.repository.get_by_code_postal(
                data.code_postal
            )

            if existing_zone and existing_zone.id != zone_id:
                raise ConflictException(
                    "Ce code postal est déjà utilisé."
                )

        # Appliquer les modifications
        zone = zone_update_to_model(data, zone)

        self.repository.update(zone)

        self.db.commit()
        self.db.refresh(zone)

        return zone_model_to_response(zone)

    # DELETE
    def delete_zone(self, zone_id: int) -> None:

        zone = self.repository.get_by_id(zone_id)

        if not zone:
            raise NotFoundException(
                f"Zone avec l'ID {zone_id} introuvable."
            )


        self.repository.delete(zone)

        self.db.commit()
