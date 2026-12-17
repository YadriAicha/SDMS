
# Importer les 6 modèles pour les enregistrer dans Base.metadata

from app.modules.zones.models import Zone
from app.modules.clients.models import ClientExpediteur
from app.modules.destinataires.models import Destinataire
from app.modules.livreurs.models import Livreur

from app.modules.colis.enums import StatutColis, PrioriteColis
from app.modules.colis.models import Colis
from app.modules.HistoriqueLivraison.models import HistoriqueLivraison
