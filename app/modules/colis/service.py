
from sqlalchemy.orm import Session

from app.modules.colis.models import Colis
from app.modules.colis.enums import StatutColis
from app.modules.HistoriqueLivraison.models import HistoriqueLivraison

from app.modules.colis.repository import ColisRepository
from app.modules.HistoriqueLivraison.repository import (
    HistoriqueLivraisonRepository
)

from app.modules.colis.schemas import (
    ColisCreate,
    ColisUpdate,
    ColisResponse
)

from app.modules.colis.mapper import (
    colis_create_to_model,
    colis_update_to_model,
    colis_model_to_response
)

from app.modules.HistoriqueLivraison.mapper import (
    historique_model_to_response
)

from app.modules.zones.repository import ZoneRepository
from app.modules.clients.repository import ClientExpediteurRepository
from app.modules.destinataires.repository import DestinataireRepository
from app.modules.livreurs.repository import LivreurRepository

from app.core.exceptions import (
    NotFoundException,
    ConflictException,
    ForbiddenException,
    BusinessRuleException
)


class ColisService:

    def __init__(self, db: Session):
        self.db = db

        # Repositories
        self.colis_repository = ColisRepository(db)
        self.historique_repository = HistoriqueLivraisonRepository(db)

        self.zone_repository = ZoneRepository(db)
        self.client_repository = ClientExpediteurRepository(db)
        self.destinataire_repository = DestinataireRepository(db)
        self.livreur_repository = LivreurRepository(db)

    # ==========================================
    # FONCTION INTERNE : AJOUTER UN HISTORIQUE
    # ==========================================

    def _add_history(
        self,
        colis: Colis,
        commentaire: str | None = None
    ) -> None:

        historique = HistoriqueLivraison(
            id_colis=colis.id,
            statut=colis.statut,
            commentaire=commentaire
        )

        self.historique_repository.create(historique)

    # ==========================================
    # CREATE
    # ==========================================

    def create_colis(self, data: ColisCreate) -> ColisResponse:

        try:
            # Vérifier le client expéditeur
            client = self.client_repository.get_by_id(
                data.id_client_expediteur
            )

            if not client:
                raise NotFoundException(
                    "Client expéditeur introuvable."
                )

            # Vérifier le destinataire
            destinataire = self.destinataire_repository.get_by_id(
                data.id_destinataire
            )

            if not destinataire:
                raise NotFoundException(
                    "Destinataire introuvable."
                )

            # Vérifier la zone
            zone = self.zone_repository.get_by_id(data.id_zone)

            if not zone:
                raise NotFoundException("Zone introuvable.")

            # Transformer le schéma en modèle SQLAlchemy
            colis = colis_create_to_model(data)

            # Valeurs contrôlées par le serveur
            colis.statut = StatutColis.CREE
            colis.id_livreur = None

            # Enregistrer le colis
            colis = self.colis_repository.create(colis)

            # S'assurer que l'ID est disponible
            self.db.flush()

            # Créer le premier historique
            self._add_history(
                colis,
                "Création du colis."
            )

            # Valider les deux opérations ensemble
            self.db.commit()
            self.db.refresh(colis)

            return colis_model_to_response(colis)

        except Exception:
            self.db.rollback()
            raise

    # ==========================================
    # READ : PAR ID
    # ==========================================

    def get_colis_by_id(self, colis_id: int) -> ColisResponse:

        colis = self.colis_repository.get_by_id(colis_id)

        if not colis:
            raise NotFoundException("Colis introuvable.")

        return colis_model_to_response(colis)

    # ==========================================
    # READ : PAR NUMERO DE SUIVI
    # ==========================================

    def get_colis_by_numero_suivi(
        self,
        numero_suivi: str
    ) -> ColisResponse:

        colis = self.colis_repository.get_by_numero_suivi(
            numero_suivi
        )

        if not colis:
            raise NotFoundException("Colis introuvable.")

        return colis_model_to_response(colis)

    # ==========================================
    # READ : TOUS LES COLIS
    # ==========================================

    def get_all_colis(
        self,
        skip: int = 0,
        limit: int = 100
    ) -> list[ColisResponse]:

        colis_list = self.colis_repository.get_all(
            skip=skip,
            limit=limit
        )

        return [
            colis_model_to_response(colis)
            for colis in colis_list
        ]

    # ==========================================
    # UPDATE
    # ==========================================

    def update_colis(
        self,
        colis_id: int,
        data: ColisUpdate
    ) -> ColisResponse:

        try:
            colis = self.colis_repository.get_by_id(colis_id)

            if not colis:
                raise NotFoundException("Colis introuvable.")

            if colis.statut == StatutColis.LIVRE:
                raise ConflictException(
                    "Un colis livré ne peut plus être modifié."
                )

            update_data = data.model_dump(exclude_unset=True)

            if not update_data:
                return colis_model_to_response(colis)

            # Champs modifiables uniquement au statut CREE
            restricted_fields = {
                "description",
                "poids",
                "ville_destination",
                "id_destinataire",
                "id_zone"
            }

            if (
                restricted_fields.intersection(update_data)
                and colis.statut != StatutColis.CREE
            ):
                raise ConflictException(
                    "Ces informations sont modifiables "
                    "uniquement au statut CREE."
                )

            # Vérifier le destinataire si nécessaire
            if "id_destinataire" in update_data:
                destinataire = self.destinataire_repository.get_by_id(
                    update_data["id_destinataire"]
                )

                if not destinataire:
                    raise NotFoundException(
                        "Destinataire introuvable."
                    )

            # Vérifier la zone si nécessaire
            if "id_zone" in update_data:
                zone = self.zone_repository.get_by_id(
                    update_data["id_zone"]
                )

                if not zone:
                    raise NotFoundException("Zone introuvable.")

            # Garder l'ancienne zone
            old_zone_id = colis.id_zone

            # Appliquer les modifications
            colis = colis_update_to_model(data, colis)

            # Si la zone change, annuler l'affectation
            if (
                "id_zone" in update_data
                and old_zone_id != colis.id_zone
                and colis.id_livreur is not None
            ):
                old_livreur_id = colis.id_livreur
                colis.id_livreur = None

                self._add_history(
                    colis,
                    f"Annulation de l'affectation du livreur "
                    f"{old_livreur_id} après changement de zone."
                )

            self.colis_repository.update(colis)

            self.db.commit()
            self.db.refresh(colis)

            return colis_model_to_response(colis)

        except Exception:
            self.db.rollback()
            raise

    # ==========================================
    # DELETE
    # ==========================================

    def delete_colis(self, colis_id: int) -> None:

        try:
            colis = self.colis_repository.get_by_id(colis_id)

            if not colis:
                raise NotFoundException("Colis introuvable.")

            if colis.statut != StatutColis.CREE:
                raise ConflictException(
                    "Seuls les colis au statut CREE "
                    "peuvent être supprimés."
                )

            # La suppression de l'historique doit être
            # assurée par la relation cascade du modèle.
            self.colis_repository.delete(colis)

            self.db.commit()

        except Exception:
            self.db.rollback()
            raise

    # ==========================================
    # ASSIGNER UN LIVREUR
    # ==========================================

    def assign_livreur(
        self,
        colis_id: int,
        livreur_id: int
    ) -> ColisResponse:

        try:
            colis = self.colis_repository.get_by_id(colis_id)

            if not colis:
                raise NotFoundException("Colis introuvable.")

            livreur = self.livreur_repository.get_by_id(livreur_id)

            if not livreur:
                raise NotFoundException("Livreur introuvable.")

            allowed_statuses = {
                StatutColis.CREE,
                StatutColis.COLLECTE,
                StatutColis.EN_STOCK
            }

            if colis.statut not in allowed_statuses:
                raise ConflictException(
                    "Affectation impossible à ce stade."
                )

            if colis.id_livreur is not None:
                raise ConflictException(
                    "Un livreur est déjà affecté à ce colis."
                )

            if livreur.id_zone != colis.id_zone:
                raise BusinessRuleException(
                    "Le livreur doit appartenir à la zone du colis."
                )

            colis.id_livreur = livreur_id

            self.colis_repository.update(colis)

            self._add_history(
                colis,
                f"Affectation du livreur {livreur_id}. "
                f"Statut actuel : {colis.statut.value}."
            )

            self.db.commit()
            self.db.refresh(colis)

            return colis_model_to_response(colis)

        except Exception:
            self.db.rollback()
            raise

    # ==========================================
    # RETIRER UN LIVREUR
    # ==========================================

    def unassign_livreur(self, colis_id: int) -> ColisResponse:

        try:
            colis = self.colis_repository.get_by_id(colis_id)

            if not colis:
                raise NotFoundException("Colis introuvable.")

            if colis.id_livreur is None:
                raise ConflictException(
                    "Aucun livreur n'est affecté à ce colis."
                )

            allowed_statuses = {
                StatutColis.CREE,
                StatutColis.COLLECTE,
                StatutColis.EN_STOCK
            }

            if colis.statut not in allowed_statuses:
                raise ConflictException(
                    "Désaffectation impossible à ce stade."
                )

            livreur_id = colis.id_livreur
            colis.id_livreur = None

            self.colis_repository.update(colis)

            self._add_history(
                colis,
                f"Désaffectation du livreur {livreur_id}. "
                f"Statut actuel : {colis.statut.value}."
            )

            self.db.commit()
            self.db.refresh(colis)

            return colis_model_to_response(colis)

        except Exception:
            self.db.rollback()
            raise

    # ==========================================
    # CHANGER LE STATUT
    # ==========================================

    def change_status(
        self,
        colis_id: int,
        new_status: StatutColis,
        livreur_id: int
    ) -> ColisResponse:

        try:
            colis = self.colis_repository.get_by_id(colis_id)

            if not colis:
                raise NotFoundException("Colis introuvable.")

            # Vérifier le livreur affecté
            if colis.id_livreur != livreur_id:
                raise ForbiddenException(
                    "Ce livreur n'est pas affecté à ce colis."
                )

            # Transitions autorisées
            transitions = {
                StatutColis.CREE: StatutColis.COLLECTE,
                StatutColis.COLLECTE: StatutColis.EN_STOCK,
                StatutColis.EN_STOCK: StatutColis.EN_TRANSIT,
                StatutColis.EN_TRANSIT: StatutColis.LIVRE
            }

            expected_status = transitions.get(colis.statut)

            if expected_status != new_status:
                raise ConflictException(
                    "Transition de statut non autorisée."
                )

            # Vérifier la preuve de livraison
            if (
                new_status == StatutColis.LIVRE
                and not colis.chemin_preuve_livraison
            ):
                raise BusinessRuleException(
                    "Une preuve de livraison est obligatoire."
                )

            old_status = colis.statut
            colis.statut = new_status

            self.colis_repository.update(colis)

            self._add_history(
                colis,
                f"Changement de statut : "
                f"{old_status.value} vers {new_status.value}."
            )

            self.db.commit()
            self.db.refresh(colis)

            return colis_model_to_response(colis)

        except Exception:
            self.db.rollback()
            raise

    # ==========================================
    # AJOUTER UNE PREUVE DE LIVRAISON
    # ==========================================

    def add_delivery_proof(
        self,
        colis_id: int,
        livreur_id: int,
        file_path: str
    ) -> ColisResponse:

        try:
            colis = self.colis_repository.get_by_id(colis_id)

            if not colis:
                raise NotFoundException("Colis introuvable.")

            if colis.id_livreur != livreur_id:
                raise ForbiddenException(
                    "Seul le livreur affecté peut ajouter une preuve."
                )

            if colis.statut != StatutColis.EN_TRANSIT:
                raise ConflictException(
                    "La preuve est autorisée uniquement "
                    "au statut EN_TRANSIT."
                )

            colis.chemin_preuve_livraison = file_path

            self.colis_repository.update(colis)

            self.db.commit()
            self.db.refresh(colis)

            return colis_model_to_response(colis)

        except Exception:
            self.db.rollback()
            raise

    # ==========================================
    # CONSULTER L'HISTORIQUE
    # ==========================================

    def get_colis_history(self, colis_id: int):

        colis = self.colis_repository.get_by_id(colis_id)

        if not colis:
            raise NotFoundException("Colis introuvable.")

        history = self.historique_repository.get_by_colis_id(
            colis_id
        )

        return [
            historique_model_to_response(item)
            for item in history
        ]
