
from sqlalchemy import String, ForeignKey
from sqlalchemy.orm import Mapped, mapped_column, relationship

from app.core.database import Base


class Livreur(Base):
    __tablename__ = "livreurs"

    id: Mapped[int] = mapped_column(primary_key=True, index=True)

    nom: Mapped[str] = mapped_column(String(100), nullable=False)
    prenom: Mapped[str] = mapped_column(String(100), nullable=False)
    telephone: Mapped[str] = mapped_column(String(20), nullable=False)
    vehicule: Mapped[str] = mapped_column(String(100), nullable=False)

    id_zone: Mapped[int] = mapped_column(
        ForeignKey("zones.id"),
        nullable=False
    )

    zone = relationship("Zone", back_populates="livreur")
    colis = relationship("Colis", back_populates="livreur")
    utilisateur =relationship("Utilisateur" ,back_populates="livreur")