
from app.modules.destinataires.models import Destinataire
from app.modules.destinataires.schemas import (
    DestinataireCreate,
    DestinataireUpdate,
    DestinataireResponse
)


def destinataire_create_to_model(
    schema: DestinataireCreate
) -> Destinataire:

    return Destinataire(**schema.model_dump())


def destinataire_update_to_model(
    schema: DestinataireUpdate,
    model: Destinataire
) -> Destinataire:

    update_data = schema.model_dump(exclude_unset=True)

    for key, value in update_data.items():
        setattr(model, key, value)

    return model


def destinataire_model_to_response(
    model: Destinataire
) -> DestinataireResponse:

    return DestinataireResponse.model_validate(model)
