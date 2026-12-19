
from sqlalchemy.orm import Session

from app.modules.clients.repository import ClientRepository
from app.modules.clients.schemas import (
    ClientCreate,
    ClientUpdate,
    ClientResponse
)
from app.modules.clients.mapper import (
    client_create_to_model,
    client_update_to_model,
    client_model_to_response
)
from app.core.exceptions import (
    NotFoundException,
    ConflictException
)


class ClientService:

    def __init__(self, db: Session):
        self.db = db
        self.repository = ClientRepository(db)

    # CREATE
    def create_client(self, data: ClientCreate) -> ClientResponse:
        try:
            existing = self.repository.get_by_email(data.email)

            if existing:
                raise ConflictException(
                    "Cette adresse email est déjà utilisée."
                )

            client = client_create_to_model(data)
            client = self.repository.create(client)

            self.db.commit()
            self.db.refresh(client)

            return client_model_to_response(client)

        except Exception:
            self.db.rollback()
            raise

    # READ
    def get_client_by_id(self, client_id: int) -> ClientResponse:
        client = self.repository.get_by_id(client_id)

        if not client:
            raise NotFoundException("Client introuvable.")

        return client_model_to_response(client)

    # READ ALL
    def get_all_clients(
        self, skip: int = 0, limit: int = 100
    ) -> list[ClientResponse]:

        clients = self.repository.get_all(skip, limit)

        return [
            client_model_to_response(client)
            for client in clients
        ]

    # UPDATE
    def update_client(
        self, client_id: int, data: ClientUpdate
    ) -> ClientResponse:

        try:
            client = self.repository.get_by_id(client_id)

            if not client:
                raise NotFoundException("Client introuvable.")

            update_data = data.model_dump(exclude_unset=True)

            if update_data.get("email") is not None:
                existing = self.repository.get_by_email(
                    update_data["email"]
                )

                if existing and existing.id != client_id:
                    raise ConflictException(
                        "Cette adresse email est déjà utilisée."
                    )

            client = client_update_to_model(data, client)
            self.repository.update(client)

            self.db.commit()
            self.db.refresh(client)

            return client_model_to_response(client)

        except Exception:
            self.db.rollback()
            raise

    # DELETE
    def delete_client(self, client_id: int) -> None:
        try:
            client = self.repository.get_by_id(client_id)

            if not client:
                raise NotFoundException("Client introuvable.")

            # Vérifier les colis associés avant suppression.
            # Cette vérification dépend de ton repository Colis.

            self.repository.delete(client)
            self.db.commit()

        except Exception:
            self.db.rollback()
            raise
