from fastapi import APIRouter, Depends, status
from sqlalchemy.orm import Session

from app.core.database import get_db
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


@router.post("/", response_model=DestinataireResponse, status_code=status.HTTP_201_CREATED)
def create_destinataire(
    data: DestinataireCreate,
    service: DestinataireService = Depends(get_destinataire_service)
):
    return service.create_destinataire(data)


@router.get("/", response_model=list[DestinataireResponse])
def get_all_destinataires(
    skip: int = 0,
    limit: int = 100,
    service: DestinataireService = Depends(get_destinataire_service)
):
    return service.get_all_destinataires(skip, limit)


@router.get("/{destinataire_id}", response_model=DestinataireResponse)
def get_destinataire(
    destinataire_id: int,
    service: DestinataireService = Depends(get_destinataire_service)
):
    return service.get_destinataire_by_id(destinataire_id)


@router.put("/{destinataire_id}", response_model=DestinataireResponse)
def update_destinataire(
    destinataire_id: int,
    data: DestinataireUpdate,
    service: DestinataireService = Depends(get_destinataire_service)
):
    return service.update_destinataire(destinataire_id, data)


@router.delete("/{destinataire_id}", status_code=status.HTTP_204_NO_CONTENT)
def delete_destinataire(
    destinataire_id: int,
    service: DestinataireService = Depends(get_destinataire_service)
):
    service.delete_destinataire(destinataire_id)