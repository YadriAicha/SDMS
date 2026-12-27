
from fastapi import APIRouter, Depends, status
from sqlalchemy.orm import Session

from app.core.database import get_db
from app.core.security import require_role
from app.modules.utilisateurs.model import RoleUtilisateur

from app.modules.colis.service import ColisService
from app.modules.colis.schemas import (
    ColisCreate,
    ColisUpdate,
    ColisResponse,
    ChangerStatutRequest,
)


router = APIRouter(
    prefix="/colis",
    tags=["Colis"]
)


def get_colis_service(db: Session = Depends(get_db)):
    return ColisService(db)


# --------------------------------------------------
# CREER UN COLIS
# Gestionnaire ou Client
# --------------------------------------------------

@router.post(
    "/",
    response_model=ColisResponse,
    status_code=status.HTTP_201_CREATED
)
def create_colis(
    data: ColisCreate,
    service: ColisService = Depends(get_colis_service),
    current_user=Depends(
        require_role([
            RoleUtilisateur.GESTIONNAIRE,
            RoleUtilisateur.CLIENT
        ])
    )
):
    return service.create_colis(data)


# --------------------------------------------------
# CONSULTER TOUS LES COLIS
# Gestionnaire uniquement
# --------------------------------------------------

@router.get(
    "/",
    response_model=list[ColisResponse]
)
def get_all_colis(
    skip: int = 0,
    limit: int = 100,
    service: ColisService = Depends(get_colis_service),
    current_user=Depends(
        require_role([RoleUtilisateur.GESTIONNAIRE])
    )
):
    return service.get_all_colis(skip, limit)


# --------------------------------------------------
# CONSULTER UN COLIS
# Gestionnaire uniquement pour le moment
# --------------------------------------------------

@router.get(
    "/{colis_id}",
    response_model=ColisResponse
)
def get_colis(
    colis_id: int,
    service: ColisService = Depends(get_colis_service),
    current_user=Depends(
        require_role([RoleUtilisateur.GESTIONNAIRE])
    )
):
    return service.get_colis_by_id(colis_id)


# --------------------------------------------------
# MODIFIER UN COLIS
# Gestionnaire uniquement
# --------------------------------------------------

@router.put(
    "/{colis_id}",
    response_model=ColisResponse
)
def update_colis(
    colis_id: int,
    data: ColisUpdate,
    service: ColisService = Depends(get_colis_service),
    current_user=Depends(
        require_role([RoleUtilisateur.GESTIONNAIRE])
    )
):
    return service.update_colis(colis_id, data)


# --------------------------------------------------
# SUPPRIMER UN COLIS
# Gestionnaire uniquement
# --------------------------------------------------

@router.delete(
    "/{colis_id}",
    status_code=status.HTTP_204_NO_CONTENT
)
def delete_colis(
    colis_id: int,
    service: ColisService = Depends(get_colis_service),
    current_user=Depends(
        require_role([RoleUtilisateur.GESTIONNAIRE])
    )
):
    service.delete_colis(colis_id)


# --------------------------------------------------
# CHANGER LE STATUT
# Gestionnaire ou Livreur
# --------------------------------------------------

@router.patch(
    "/{colis_id}/statut",
    response_model=ColisResponse
)
def changer_statut(
    colis_id: int,
    data: ChangerStatutRequest,
    service: ColisService = Depends(get_colis_service),
    current_user=Depends(
        require_role([
            RoleUtilisateur.GESTIONNAIRE,
            RoleUtilisateur.LIVREUR
        ])
    )
):
    return service.changer_statut(
        colis_id=colis_id,
        livreur_id=data.livreur_id,
        commentaire=data.commentaire
    )


# --------------------------------------------------
# CONSULTER L'HISTORIQUE
# Gestionnaire uniquement pour le moment
# --------------------------------------------------

@router.get("/{colis_id}/historique")
def get_historique(
    colis_id: int,
    service: ColisService = Depends(get_colis_service),
    current_user=Depends(
        require_role([RoleUtilisateur.GESTIONNAIRE])
    )
):
    return service.get_historique_colis(colis_id)
