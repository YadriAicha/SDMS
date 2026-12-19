
from sqlalchemy.orm import Session

from app.modules.destinataires.repository import DestinataireRepository
from app.modules.destinataires.schemas import (
    DestinataireCreate,
    DestinataireUpdate,
    DestinataireResponse
)
from app.modules.destinataires.mapper import (
    destinataire_create_to_model,
    destinataire_update_to_model,
    destinataire_model_to_response
)
from app.core.exceptions import (
    NotFoundException,
    ConflictException
)


class DestinataireService:

    def __init__(self, db: Session):
        self.db = db
        self.repository = DestinataireRepository(db)

    # CREATE
    def create_destinataire(
        self, data: DestinataireCreate
    ) -> DestinataireResponse:

        try:
            if data.email:
                existing = self.repository.get_by_email(data.email)

                if existing:
                    raise ConflictException(
                        "Cette adresse email est déjà utilisée."
                    )

            destinataire = destinataire_create_to_model(data)
            destinataire = self.repository.create(destinataire)

            self.db.commit()
            self.db.refresh(destinataire)

            return destinataire_model_to_response(destinataire)

        except Exception:
            self.db.rollback()
            raise

    # READ
    def get_destinataire_by_id(
        self, destinataire_id: int
    ) -> DestinataireResponse:

        destinataire = self.repository.get_by_id(destinataire_id)

        if not destinataire:
            raise NotFoundException("Destinataire introuvable.")

        return destinataire_model_to_response(destinataire)

    # READ ALL
    def get_all_destinataires(
        self, skip: int = 0, limit: int = 100
    ) -> list[DestinataireResponse]:

        destinataires = self.repository.get_all(skip, limit)

        return [
            destinataire_model_to_response(item)
            for item in destinataires
        ]

    # UPDATE
    def update_destinataire(
        self,
        destinataire_id: int,
        data: DestinataireUpdate
    ) -> DestinataireResponse:

        try:
            destinataire = self.repository.get_by_id(destinataire_id)

            if not destinataire:
                raise NotFoundException("Destinataire introuvable.")

            update_data = data.model_dump(exclude_unset=True)

            if update_data.get("email") is not None:
                existing = self.repository.get_by_email(
                    update_data["email"]
                )

                if existing and existing.id != destinataire_id:
                    raise ConflictException(
                        "Cette adresse email est déjà utilisée."
                    )

            destinataire = destinataire_update_to_model(
                data, destinataire
            )

            self.repository.update(destinataire)

            self.db.commit()
            self.db.refresh(destinataire)

            return destinataire_model_to_response(destinataire)

        except Exception:
            self.db.rollback()
            raise

    # DELETE
    def delete_destinataire(self, destinataire_id: int) -> None:

        try:
            destinataire = self.repository.get_by_id(destinataire_id)

            if not destinataire:
                raise NotFoundException("Destinataire introuvable.")

            # Vérifier si des colis sont associés au destinataire.

            self.repository.delete(destinataire)
            self.db.commit()

        except Exception:
            self.db.rollback()
            raise
