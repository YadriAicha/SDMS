
from app.modules.colis.historique_models import HistoriqueLivraison
from app.modules.colis.historique_schemas import HistoriqueResponse


def historique_model_to_response(
    model: HistoriqueLivraison
) -> HistoriqueResponse:

    return HistoriqueResponse.model_validate(model)
