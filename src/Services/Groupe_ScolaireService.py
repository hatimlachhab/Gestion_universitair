from DAOs.GroupeScolaireDAO import GroupeScolaireDAO

from Models.GroupeScolaire import GroupeScolaire
from Services.BaseService import BaseService
from mysql.connector import IntegrityError

from Services.FiliereService import FiliereService
from Services.NiveauService import NiveauService
from Services.SectionService import SectionService
from Services.GroupeService import GroupeService
from Services.Annee_scolaireService import Annee_scolaireService

class Groupe_ScolaireService(BaseService):
    def __init__(self,groupe_scolaire_dao: GroupeScolaireDAO,
                 niveau_service: NiveauService,
                 filiere_service: FiliereService,
                 section_service: SectionService,
                 groupe_service: GroupeService,
                 annee_scolaire_service: Annee_scolaireService
                ):
        self._dao = groupe_scolaire_dao
        self._niveau_service = niveau_service 
        self._filiere_service = filiere_service
        self._section_service = section_service
        self._groupe_service = groupe_service
        self._annee_scolaire_service = annee_scolaire_service

    def add(self, groupe_scolaire: GroupeScolaire) -> GroupeScolaire:
        if not isinstance(groupe_scolaire, GroupeScolaire):
            raise TypeError("L'objet fourni n'est pas une instance de GroupeScolaire")
        try:
            return self._dao.add(groupe_scolaire)
        except IntegrityError:
            raise ValueError(f"Le Groupe Scolaire ID: '{groupe_scolaire.id}' existe déjà (contrainte d'unicité).")
    
    def add_interactive(self,niveau_id, filiere_id, section_id,
                        groupe_id, annee_scolaire_id) -> GroupeScolaire:
        
        niveau = self._niveau_service.get_by_id(niveau_id)
        filiere = self._filiere_service.get_by_id(filiere_id)
        section = self._section_service.get_by_id(section_id)
        groupe = self._groupe_service.get_by_id(groupe_id)
        annee_scolaire = self._annee_scolaire_service.get_by_id(annee_scolaire_id)

        groupe_scolaire = GroupeScolaire(
            niveau=niveau,
            filiere=filiere,
            section=section,
            groupe=groupe,
            annee_scolaire=annee_scolaire
        )
        
        return self.add(groupe_scolaire)    
    
    def get_by_id(self, id: int) -> GroupeScolaire:
        if not isinstance(id,int) or id <= 0:
            raise ValueError("L'ID doit être un entier positif.")
        objet = self._dao.get_by_id(id)
        if objet is None:
            raise ValueError(f"Aucun groupe scolaire trouvé avec ID: {id}.")
        return objet

    def get_all(self) -> list[GroupeScolaire]:
        return self._dao.get_all()

    def update(self, groupe_scolaire: GroupeScolaire) -> GroupeScolaire:
        if not isinstance(groupe_scolaire, GroupeScolaire):
            raise TypeError("L'objet fourni n'est pas une instance de GroupeScolaire")

        self._dao.get_by_id(groupe_scolaire.id)
    
        try:
            return self._dao.update(groupe_scolaire)
        except IntegrityError:
            raise ValueError(f"Conflit lors de la mise à jour du groupe scolaire {groupe_scolaire.id}.")
    
    def delete(self, id: int) -> bool:
        self.get_by_id(id)
        return self._dao.delete(id)
    
    def get_niveau_by_id(self, niveau_id: int):
        return self._niveau_service.get_by_id(niveau_id)

    def get_filiere_by_id(self, filiere_id: int):
        return self._filiere_service.get_by_id(filiere_id)

    def get_section_by_id(self, section_id: int):
        return self._section_service.get_by_id(section_id)
    
    def get_groupe_by_id(self, groupe_id: int):
        return self._groupe_service.get_by_id(groupe_id)
    
    def get_annee_scolaire_by_id(self, annee_scolaire_id: int):
        return self._annee_scolaire_service.get_by_id(annee_scolaire_id)
    
    def get_all_niveaux(self):
        return self._niveau_service.get_all()

    def get_all_filieres(self):
        return self._filiere_service.get_all()

    def get_all_sections(self):
        return self._section_service.get_all()
    
    def get_all_groupes(self):
        return self._groupe_service.get_all()
    
    def get_all_annees_scolaires(self):
        return self._annee_scolaire_service.get_all()