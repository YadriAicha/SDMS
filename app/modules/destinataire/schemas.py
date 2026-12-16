
from pydantic import BaseModel, Field, ConfigDict, EmailStr


class DestinataireCreate(BaseModel):
    nom: str = Field(min_length=2, max_length=100)
    prenom: str = Field(min_length=2, max_length=100)
    email: EmailStr | None = None
    telephone: str = Field(min_length=8, max_length=20)
    adresse: str = Field(min_length=3, max_length=255)


class DestinataireUpdate(BaseModel):
    nom: str | None = Field(default=None, min_length=2, max_length=100)
    prenom: str | None = Field(default=None, min_length=2, max_length=100)
    email: EmailStr | None = None
    telephone: str | None = Field(default=None, min_length=8, max_length=20)
    adresse: str | None = Field(default=None, min_length=3, max_length=255)


class DestinataireResponse(BaseModel):
    id: int
    nom: str
    prenom: str
    email: EmailStr | None
    telephone: str
    adresse: str

    model_config = ConfigDict(from_attributes=True)
