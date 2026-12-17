
from app.modules.HistoriqueLivraison.models import HistoriqueLivraison
from app.modules.HistoriqueLivraison.schemas import HistoriqueResponse


def historique_model_to_response(
    model: HistoriqueLivraison
) -> HistoriqueResponse:

    return HistoriqueResponse.model_validate(model)
