
from app.modules.colis.models import Colis
from app.modules.colis.colis_schemas import (
    ColisCreate,
    ColisUpdate,
    ColisResponse
)


def colis_create_to_model(schema: ColisCreate) -> Colis:
    return Colis(**schema.model_dump())


def colis_update_to_model(
    schema: ColisUpdate,
    model: Colis
) -> Colis:

    update_data = schema.model_dump(exclude_unset=True)

    for key, value in update_data.items():
        setattr(model, key, value)

    return model


def colis_model_to_response(model: Colis) -> ColisResponse:
    return ColisResponse.model_validate(model)
