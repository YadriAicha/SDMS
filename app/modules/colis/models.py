
from sqlalchemy import (
    String,
    Text,
    ForeignKey,
    Numeric,
    Enum,
    DateTime,
    CheckConstraint,
    func
)
from sqlalchemy.orm import Mapped, mapped_column, relationship

from app.core.database import Base
from app.modules.colis.historique_models import HistoriqueLivraison
from app.modules.colis.enums import StatutColis, PrioriteColis


class Colis(Base):
    __tablename__ = "colis"

    __table_args__ = (
        CheckConstraint(
            "poids > 0",
            name="ck_colis_poids_positif"
        ),
    )

    id: Mapped[int] = mapped_column(
        primary_key=True,
        index=True
    )

    numero_suivi: Mapped[str] = mapped_column(
        String(30),
        unique=True,
        nullable=False,
        index=True
    )

    description: Mapped[str] = mapped_column(
        Text,
        nullable=False
    )

    poids: Mapped[float] = mapped_column(
        Numeric(10, 2),
        nullable=False
    )

    statut: Mapped[StatutColis] = mapped_column(
        Enum(StatutColis),
        nullable=False,
        default=StatutColis.CREE
    )

    priorite: Mapped[PrioriteColis] = mapped_column(
        Enum(PrioriteColis),
        nullable=False,
        default=PrioriteColis.NORMALE
    )

    ville_destination: Mapped[str] = mapped_column(
        String(100),
        nullable=False
    )

    date_creation: Mapped[DateTime] = mapped_column(
        DateTime(timezone=True),
        server_default=func.now(),
        nullable=False
    )

    chemin_preuve_livraison: Mapped[str | None] = mapped_column(
        String(500),
        nullable=True
    )

    id_client_expediteur: Mapped[int] = mapped_column(
        ForeignKey("clients_expediteurs.id"),
        nullable=False
    )

    id_destinataire: Mapped[int] = mapped_column(
        ForeignKey("destinataires.id"),
        nullable=False
    )

    id_zone: Mapped[int] = mapped_column(
        ForeignKey("zones.id"),
        nullable=False
    )

    id_livreur: Mapped[int | None] = mapped_column(
        ForeignKey("livreurs.id"),
        nullable=True
    )

    client_expediteur = relationship(
        "ClientExpediteur",
        back_populates="colis"
    )

    destinataire = relationship(
        "Destinataire",
        back_populates="colis"
    )

    zone = relationship(
        "Zone",
        back_populates="colis"
    )

    livreur = relationship(
        "Livreur",
        back_populates="colis"
    )

    historiques = relationship(
        "HistoriqueLivraison",
        back_populates="colis",
        cascade="all, delete-orphan"
    )
