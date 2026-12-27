
from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session

from app.core.database import get_db
from app.core.security import require_role
from app.modules.utilisateurs.model import RoleUtilisateur

from app.modules.colis.service import ColisService
from app.modules.HistoriqueLivraison.schemas import HistoriqueResponse


router = APIRouter(
    prefix="/historique",
    tags=["Historique"]
)


def get_colis_service(db: Session = Depends(get_db)):
    return ColisService(db)


# Consulter l'historique d'un colis
# Gestionnaire, Livreur ou Client
@router.get(
    "/colis/{colis_id}",
    response_model=list[HistoriqueResponse]
)
def get_historique_colis(
    colis_id: int,
    service: ColisService = Depends(get_colis_service),
    current_user=Depends(
        require_role([
            RoleUtilisateur.GESTIONNAIRE,
            RoleUtilisateur.LIVREUR,
            RoleUtilisateur.CLIENT
        ])
    )
):
    return service.get_historique_colis(colis_id)
