
from sqlalchemy.orm import Session

from app.modules.livreurs.repository import LivreurRepository
from app.modules.livreurs.schemas import (
    LivreurCreate,
    LivreurUpdate,
    LivreurResponse
)
from app.modules.livreurs.mapper import (
    livreur_create_to_model,
    livreur_update_to_model,
    livreur_model_to_response
)
from app.modules.zones.repository import ZoneRepository
from app.core.exceptions import (
    NotFoundException,
    ConflictException,
    BusinessRuleException
)


class LivreurService:

    def __init__(self, db: Session):
        self.db = db
        self.repository = LivreurRepository(db)
        self.zone_repository = ZoneRepository(db)

    # CREATE
    def create_livreur(
        self, data: LivreurCreate
    ) -> LivreurResponse:

        try:
            zone = self.zone_repository.get_by_id(data.id_zone)

            if not zone:
                raise NotFoundException("Zone introuvable.")

            existing = self.repository.get_by_telephone(
                data.telephone
            )

            if existing:
                raise ConflictException(
                    "Ce numéro de téléphone est déjà utilisé."
                )

            livreur = livreur_create_to_model(data)
            livreur = self.repository.create(livreur)

            self.db.commit()
            self.db.refresh(livreur)

            return livreur_model_to_response(livreur)

        except Exception:
            self.db.rollback()
            raise

    # READ
    def get_livreur_by_id(self, livreur_id: int) -> LivreurResponse:

        livreur = self.repository.get_by_id(livreur_id)

        if not livreur:
            raise NotFoundException("Livreur introuvable.")

        return livreur_model_to_response(livreur)

    # READ ALL
    def get_all_livreurs(
        self, skip: int = 0, limit: int = 100
    ) -> list[LivreurResponse]:

        livreurs = self.repository.get_all(skip, limit)

        return [
            livreur_model_to_response(item)
            for item in livreurs
        ]

    # UPDATE
    def update_livreur(
        self, livreur_id: int, data: LivreurUpdate
    ) -> LivreurResponse:

        try:
            livreur = self.repository.get_by_id(livreur_id)

            if not livreur:
                raise NotFoundException("Livreur introuvable.")

            update_data = data.model_dump(exclude_unset=True)

            if "id_zone" in update_data:
                zone = self.zone_repository.get_by_id(
                    update_data["id_zone"]
                )

                if not zone:
                    raise NotFoundException("Zone introuvable.")

                # Vérifier qu'aucun colis non livré
                # n'est affecté à ce livreur.
                # À implémenter avec ColisRepository.

            if update_data.get("telephone") is not None:
                existing = self.repository.get_by_telephone(
                    update_data["telephone"]
                )

                if existing and existing.id != livreur_id:
                    raise ConflictException(
                        "Ce numéro de téléphone est déjà utilisé."
                    )

            livreur = livreur_update_to_model(data, livreur)
            self.repository.update(livreur)

            self.db.commit()
            self.db.refresh(livreur)

            return livreur_model_to_response(livreur)

        except Exception:
            self.db.rollback()
            raise

    # DELETE
    def delete_livreur(self, livreur_id: int) -> None:

        try:
            livreur = self.repository.get_by_id(livreur_id)

            if not livreur:
                raise NotFoundException("Livreur introuvable.")

            # Vérifier les colis associés avant suppression.
            # À implémenter avec ColisRepository.

            self.repository.delete(livreur)
            self.db.commit()

        except Exception:
            self.db.rollback()
            raise
