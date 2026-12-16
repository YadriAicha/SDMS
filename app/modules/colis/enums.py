
import enum


class StatutColis(str, enum.Enum):
    CREE = "CREE"
    COLLECTE = "COLLECTE"
    EN_STOCK = "EN_STOCK"
    EN_TRANSIT = "EN_TRANSIT"
    LIVRE = "LIVRE"


class PrioriteColis(str, enum.Enum):
    BASSE = "BASSE"
    NORMALE = "NORMALE"
    HAUTE = "HAUTE"
