
# Importer les 6 modèles pour les enregistrer dans Base.metadata

from app.modules.zone.models import Zone
from app.modules.clients.models import ClientExpediteur
from app.modules.destinataire.models import Destinataire
from app.modules.livreurs.models import Livreur

from app.modules.colis.enums import StatutColis, PrioriteColis
from app.modules.colis.models import Colis
from app.modules.colis.historique_models import HistoriqueLivraison
