from fastapi import APIRouter, Depends, status
from sqlalchemy.orm import Session

from app.core.database import get_db
from app.modules.clients.service import ClientService
from app.modules.clients.schemas import (
    ClientCreate,
    ClientUpdate,
    ClientResponse
)

from app.core.security import require_role
from app.modules.utilisateurs.model import RoleUtilisateur

router = APIRouter(
    prefix="/clients",
    tags=["Clients"],
    dependencies=[
        Depends(require_role([RoleUtilisateur.GESTIONNAIRE]))
    ]
)


def get_client_service(db: Session = Depends(get_db)):
    return ClientService(db)


@router.post("/", response_model=ClientResponse, status_code=status.HTTP_201_CREATED)
def create_client(
    data: ClientCreate,
    service: ClientService = Depends(get_client_service),
):
    return service.create_client(data)


@router.get("/", response_model=list[ClientResponse])
def get_all_clients(
    skip: int = 0,
    limit: int = 100,
    service: ClientService = Depends(get_client_service),
):
    return service.get_all_clients(skip, limit)


@router.get("/{client_id}", response_model=ClientResponse)
def get_client(
    client_id: int,
    service: ClientService = Depends(get_client_service),
):
    return service.get_client_by_id(client_id)


@router.put("/{client_id}", response_model=ClientResponse)
def update_client(
    client_id: int,
    data: ClientUpdate,
    service: ClientService = Depends(get_client_service),
):
    return service.update_client(client_id, data)


@router.delete("/{client_id}", status_code=status.HTTP_204_NO_CONTENT)
def delete_client(
    client_id: int,
    service: ClientService = Depends(get_client_service),
):
    service.delete_client(client_id)