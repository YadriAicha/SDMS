
from decimal import Decimal

from pydantic import BaseModel, Field, ConfigDict

from app.modules.colis.enums import StatutColis, PrioriteColis


class ColisCreate(BaseModel):
    description: str = Field(min_length=3, max_length=500)
    poids: Decimal = Field(gt=0, max_digits=10, decimal_places=2)
    ville_destination: str = Field(min_length=2, max_length=100)
    id_client_expediteur: int = Field(gt=0)
    id_destinataire: int = Field(gt=0)
    id_zone: int = Field(gt=0)
    priorite: PrioriteColis = PrioriteColis.NORMALE


class ColisUpdate(BaseModel):
    description: str | None = Field(default=None, min_length=3, max_length=500)
    poids: Decimal | None = Field(
        default=None, gt=0, max_digits=10, decimal_places=2
    )
    ville_destination: str | None = Field(default=None, min_length=2, max_length=100)
    id_destinataire: int | None = Field(default=None, gt=0)
    id_zone: int | None = Field(default=None, gt=0)
    priorite: PrioriteColis | None = None


class ColisResponse(BaseModel):
    id: int
    numero_suivi: str
    description: str
    poids: Decimal
    statut: StatutColis
    priorite: PrioriteColis
    ville_destination: str
    id_client_expediteur: int
    id_destinataire: int
    id_zone: int
    id_livreur: int | None
    chemin_preuve_livraison: str | None

    model_config = ConfigDict(from_attributes=True)

class ChangerStatutRequest(BaseModel):
    livreur_id: int
    commentaire: str | None = None