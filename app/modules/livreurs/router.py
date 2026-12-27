
from fastapi import APIRouter, Depends, status
from sqlalchemy.orm import Session

from app.core.database import get_db
from app.core.security import require_role
from app.modules.utilisateurs.model import RoleUtilisateur

from app.modules.livreurs.service import LivreurService
from app.modules.livreurs.schemas import (
    LivreurCreate,
    LivreurUpdate,
    LivreurResponse
)

router = APIRouter(
    prefix="/livreurs",
    tags=["Livreurs"]
)


def get_livreur_service(db: Session = Depends(get_db)):
    return LivreurService(db)


# Créer un livreur : Gestionnaire uniquement
@router.post(
    "/",
    response_model=LivreurResponse,
    status_code=status.HTTP_201_CREATED
)
def create_livreur(
    data: LivreurCreate,
    service: LivreurService = Depends(get_livreur_service),
    current_user=Depends(
        require_role([RoleUtilisateur.GESTIONNAIRE])
    )
):
    return service.create_livreur(data)


# Consulter tous les livreurs : Gestionnaire uniquement
@router.get(
    "/",
    response_model=list[LivreurResponse]
)
def get_all_livreurs(
    skip: int = 0,
    limit: int = 100,
    service: LivreurService = Depends(get_livreur_service),
    current_user=Depends(
        require_role([RoleUtilisateur.GESTIONNAIRE])
    )
):
    return service.get_all_livreurs(skip, limit)


# Consulter une fiche : Gestionnaire ou Livreur
@router.get(
    "/{livreur_id}",
    response_model=LivreurResponse
)
def get_livreur(
    livreur_id: int,
    service: LivreurService = Depends(get_livreur_service),
    current_user=Depends(
        require_role([
            RoleUtilisateur.GESTIONNAIRE,
            RoleUtilisateur.LIVREUR
        ])
    )
):
    return service.get_livreur_by_id(livreur_id)


# Modifier une fiche : Gestionnaire uniquement
@router.put(
    "/{livreur_id}",
    response_model=LivreurResponse
)
def update_livreur(
    livreur_id: int,
    data: LivreurUpdate,
    service: LivreurService = Depends(get_livreur_service),
    current_user=Depends(
        require_role([RoleUtilisateur.GESTIONNAIRE])
    )
):
    return service.update_livreur(livreur_id, data)


# Supprimer un livreur : Gestionnaire uniquement
@router.delete(
    "/{livreur_id}",
    status_code=status.HTTP_204_NO_CONTENT
)
def delete_livreur(
    livreur_id: int,
    service: LivreurService = Depends(get_livreur_service),
    current_user=Depends(
        require_role([RoleUtilisateur.GESTIONNAIRE])
    )
):
    service.delete_livreur(livreur_id)
