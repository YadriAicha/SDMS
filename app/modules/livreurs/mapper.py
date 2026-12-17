
from app.modules.livreurs.models import Livreur
from app.modules.livreurs.schemas import (
    LivreurCreate,
    LivreurUpdate,
    LivreurResponse
)


def livreur_create_to_model(schema: LivreurCreate) -> Livreur:
    return Livreur(**schema.model_dump())


def livreur_update_to_model(schema: LivreurUpdate,model: Livreur) -> Livreur:

    update_data = schema.model_dump(exclude_unset=True)

    for key, value in update_data.items():
        setattr(model, key, value)

    return model


def livreur_model_to_response(model: Livreur) -> LivreurResponse:
    return LivreurResponse.model_validate(model)
