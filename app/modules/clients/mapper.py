
from app.modules.clients.models import ClientExpediteur
from app.modules.clients.schemas import (
    ClientCreate,
    ClientUpdate,
    ClientResponse
)


def client_create_to_model(schema: ClientCreate) -> ClientExpediteur:
    return ClientExpediteur(**schema.model_dump())


def client_update_to_model(schema: ClientUpdate,model: ClientExpediteur) -> ClientExpediteur:

    update_data = schema.model_dump(exclude_unset=True)

    for key, value in update_data.items():
        setattr(model, key, value)

    return model


def client_model_to_response(model: ClientExpediteur) -> ClientResponse:

    return ClientResponse.model_validate(model)
