
import enum
from datetime import datetime, timezone

from sqlalchemy import (
    String,
    Integer,
    DateTime,
    ForeignKey,
    Enum,
)
from sqlalchemy.orm import Mapped, mapped_column, relationship

from app.core.database import Base


# 1. Definition des roles
class RoleUtilisateur(str, enum.Enum):
    GESTIONNAIRE = "GESTIONNAIRE"
    LIVREUR = "LIVREUR"
    CLIENT = "CLIENT"


# 2. Modele Utilisateur
class Utilisateur(Base):

    __tablename__ = "utilisateurs"

    # Identifiant
    id: Mapped[int] = mapped_column(
        Integer,
        primary_key=True,
        index=True
    )

    # Email unique
    email: Mapped[str] = mapped_column(
        String(255),
        unique=True,
        index=True,
        nullable=False
    )

    # Hash du mot de passe 
    password_hash: Mapped[str] = mapped_column(
        String(255),
        nullable=False
    )

    # Rôle de l'utilisateur
    role: Mapped[RoleUtilisateur] = mapped_column(
        Enum(
            RoleUtilisateur,
            name="role_utilisateur",
            values_callable=lambda enum_cls: [
                role.value for role in enum_cls
            ]
        ),
        nullable=False
    )

    # Date de creation
    created_at: Mapped[datetime] = mapped_column(
        DateTime(timezone=True),
        default=lambda: datetime.now(timezone.utc),
        nullable=False
    )

    # Relation avec la fiche Livreur
    livreur_id: Mapped[int | None] = mapped_column(
        ForeignKey("livreurs.id", ondelete="RESTRICT"),
        unique=True,
        nullable=True
    )

    # Relation avec la fiche Client
    client_id: Mapped[int | None] = mapped_column(
        ForeignKey("clients_expediteurs.id", ondelete="RESTRICT"),
        unique=True,
        nullable=True
    )

    # Relationships
    livreur =relationship("Livreur" ,back_populates="utilisateur")
    client =relationship("ClientExpediteur" ,back_populates="utilisateur")
    
