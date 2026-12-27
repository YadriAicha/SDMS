
from fastapi import APIRouter, Depends, status
from sqlalchemy.orm import Session

from app.core.database import get_db
from app.core.security import require_role
from app.modules.utilisateurs.model import RoleUtilisateur

from app.modules.zones.service import ZoneService
from app.modules.zones.schema import (
    ZoneCreate,
    ZoneUpdate,
    ZoneResponse
)

router = APIRouter(
    prefix="/zones",
    tags=["Zones"]
)


def get_zone_service(db: Session = Depends(get_db)):
    return ZoneService(db)


# Créer une zone : Gestionnaire uniquement
@router.post(
    "/",
    response_model=ZoneResponse,
    status_code=status.HTTP_201_CREATED
)
def create_zone(
    data: ZoneCreate,
    service: ZoneService = Depends(get_zone_service),
    current_user=Depends(
        require_role([RoleUtilisateur.GESTIONNAIRE])
    )
):
    return service.create_zone(data)


# Consulter toutes les zones : Tous les rôles
@router.get(
    "/",
    response_model=list[ZoneResponse]
)
def get_all_zones(
    skip: int = 0,
    limit: int = 100,
    service: ZoneService = Depends(get_zone_service),
    current_user=Depends(
        require_role([
            RoleUtilisateur.GESTIONNAIRE,
            RoleUtilisateur.LIVREUR,
            RoleUtilisateur.CLIENT
        ])
    )
):
    return service.get_all_zones(skip, limit)


# Consulter une zone : Tous les rôles
@router.get(
    "/{zone_id}",
    response_model=ZoneResponse
)
def get_zone(
    zone_id: int,
    service: ZoneService = Depends(get_zone_service),
    current_user=Depends(
        require_role([
            RoleUtilisateur.GESTIONNAIRE,
            RoleUtilisateur.LIVREUR,
            RoleUtilisateur.CLIENT
        ])
    )
):
    return service.get_zone_by_id(zone_id)


# Modifier une zone : Gestionnaire uniquement
@router.put(
    "/{zone_id}",
    response_model=ZoneResponse
)
def update_zone(
    zone_id: int,
    data: ZoneUpdate,
    service: ZoneService = Depends(get_zone_service),
    current_user=Depends(
        require_role([RoleUtilisateur.GESTIONNAIRE])
    )
):
    return service.update_zone(zone_id, data)


# Supprimer une zone : Gestionnaire uniquement
@router.delete(
    "/{zone_id}",
    status_code=status.HTTP_204_NO_CONTENT
)
def delete_zone(
    zone_id: int,
    service: ZoneService = Depends(get_zone_service),
    current_user=Depends(
        require_role([RoleUtilisateur.GESTIONNAIRE])
    )
):
    service.delete_zone(zone_id)
