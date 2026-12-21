from fastapi import APIRouter, Depends, status
from sqlalchemy.orm import Session

from app.core.database import get_db
from app.modules.colis.service import ColisService
from app.modules.colis.schemas import (
    ColisCreate,
    ColisUpdate,
    ColisResponse,
    ChangerStatutRequest
)

router = APIRouter(
    prefix="/colis",
    tags=["Colis"]
)


def get_colis_service(db: Session = Depends(get_db)):
    return ColisService(db)


@router.post("/", response_model=ColisResponse, status_code=status.HTTP_201_CREATED)
def create_colis(
    data: ColisCreate,
    service: ColisService = Depends(get_colis_service)
):
    return service.create_colis(data)


@router.get("/", response_model=list[ColisResponse])
def get_all_colis(
    skip: int = 0,
    limit: int = 100,
    service: ColisService = Depends(get_colis_service)
):
    return service.get_all_colis(skip, limit)


@router.get("/{colis_id}", response_model=ColisResponse)
def get_colis(
    colis_id: int,
    service: ColisService = Depends(get_colis_service)
):
    return service.get_colis_by_id(colis_id)


@router.put("/{colis_id}", response_model=ColisResponse)
def update_colis(
    colis_id: int,
    data: ColisUpdate,
    service: ColisService = Depends(get_colis_service)
):
    return service.update_colis(colis_id, data)


@router.delete("/{colis_id}", status_code=status.HTTP_204_NO_CONTENT)
def delete_colis(
    colis_id: int,
    service: ColisService = Depends(get_colis_service)
):
    service.delete_colis(colis_id)


@router.patch("/{colis_id}/statut", response_model=ColisResponse)
def changer_statut(
    colis_id: int,
    data: ChangerStatutRequest,
    service: ColisService = Depends(get_colis_service)
):
    return service.changer_statut(
        colis_id=colis_id,
        livreur_id=data.livreur_id,
        commentaire=data.commentaire
    )


@router.get("/{colis_id}/historique")
def get_historique(
    colis_id: int,
    service: ColisService = Depends(get_colis_service)
):
    return service.get_historique_colis(colis_id)