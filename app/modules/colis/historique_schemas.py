
from datetime import datetime

from pydantic import BaseModel, ConfigDict

from app.modules.colis.enums import StatutColis


class HistoriqueResponse(BaseModel):
    id: int
    id_colis: int
    statut: StatutColis
    date_changement: datetime
    commentaire: str | None

    model_config = ConfigDict(from_attributes=True)
