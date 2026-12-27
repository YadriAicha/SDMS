
from fastapi import APIRouter, Depends, status
from sqlalchemy.orm import Session

from app.core.database import get_db
from app.core.security import require_role
from app.modules.utilisateurs.model import RoleUtilisateur

from app.modules.destinataires.service import DestinataireService
from app.modules.destinataires.schemas import (
    DestinataireCreate,
    DestinataireUpdate,
    DestinataireResponse
)

router = APIRouter(
    prefix="/destinataires",
    tags=["Destinataires"]
)


def get_destinataire_service(db: Session = Depends(get_db)):
    return DestinataireService(db)


# Créer un destinataire : Gestionnaire ou Client
@router.post(
    "/",
    response_model=DestinataireResponse,
    status_code=status.HTTP_201_CREATED
)
def create_destinataire(
    data: DestinataireCreate,
    service: DestinataireService = Depends(get_destinataire_service),
    current_user=Depends(
        require_role([
            RoleUtilisateur.GESTIONNAIRE,
            RoleUtilisateur.CLIENT
        ])
    )
):
    return service.create_destinataire(data)


# Consulter tous les destinataires : Gestionnaire
@router.get(
    "/",
    response_model=list[DestinataireResponse]
)
def get_all_destinataires(
    skip: int = 0,
    limit: int = 100,
    service: DestinataireService = Depends(get_destinataire_service),
    current_user=Depends(
        require_role([RoleUtilisateur.GESTIONNAIRE])
    )
):
    return service.get_all_destinataires(skip, limit)


# Consulter un destinataire : Gestionnaire, Livreur ou Client
@router.get(
    "/{destinataire_id}",
    response_model=DestinataireResponse
)
def get_destinataire(
    destinataire_id: int,
    service: DestinataireService = Depends(get_destinataire_service),
    current_user=Depends(
        require_role([
            RoleUtilisateur.GESTIONNAIRE,
            RoleUtilisateur.LIVREUR,
            RoleUtilisateur.CLIENT
        ])
    )
):
    return service.get_destinataire_by_id(destinataire_id)


# Modifier un destinataire : Gestionnaire ou Client
@router.put(
    "/{destinataire_id}",
    response_model=DestinataireResponse
)
def update_destinataire(
    destinataire_id: int,
    data: DestinataireUpdate,
    service: DestinataireService = Depends(get_destinataire_service),
    current_user=Depends(
        require_role([
            RoleUtilisateur.GESTIONNAIRE,
            RoleUtilisateur.CLIENT
        ])
    )
):
    return service.update_destinataire(destinataire_id, data)


# Supprimer un destinataire : Gestionnaire
@router.delete(
    "/{destinataire_id}",
    status_code=status.HTTP_204_NO_CONTENT
)
def delete_destinataire(
    destinataire_id: int,
    service: DestinataireService = Depends(get_destinataire_service),
    current_user=Depends(
        require_role([RoleUtilisateur.GESTIONNAIRE])
    )
):
    service.delete_destinataire(destinataire_id)
