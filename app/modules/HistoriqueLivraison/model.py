
from sqlalchemy import ForeignKey, Enum, DateTime, Text, func
from sqlalchemy.orm import Mapped, mapped_column, relationship

from app.core.database import Base
from app.modules.colis.enums import StatutColis


class HistoriqueLivraison(Base):
    __tablename__ = "historiques_livraison"

    id: Mapped[int] = mapped_column(
        primary_key=True,
        index=True
    )

    id_colis: Mapped[int] = mapped_column(
        ForeignKey("colis.id", ondelete="CASCADE"),
        nullable=False
    )

    statut: Mapped[StatutColis] = mapped_column(
        Enum(StatutColis),
        nullable=False
    )

    date_changement: Mapped[DateTime] = mapped_column(
        DateTime(timezone=True),
        server_default=func.now(),
        nullable=False
    )

    commentaire: Mapped[str | None] = mapped_column(
        Text,
        nullable=True
    )

    colis = relationship(
        "Colis",
        back_populates="historiques"
    )
