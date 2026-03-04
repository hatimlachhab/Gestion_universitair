from DAOs.CoursDAO import CoursDAO
from Models.Cours import Cours
from Services.BaseService import BaseService
from mysql.connector import IntegrityError

from Services.PolycopeService import PolycopeService
from Services.SalleService import SalleService
from Services.Groupe_ScolaireService import Groupe_ScolaireService
from Services.ProfesseurService import ProfesseurService

class CoursService(BaseService):
    def __init__(self,cours_dao: CoursDAO,
                 groupe_scolaire_service: Groupe_ScolaireService,
                 professeur_service: ProfesseurService,
                 polycope_service: PolycopeService,
                 salle_service: SalleService,
                 
                ):
        self._dao = cours_dao
        self._groupe_scolaire_service = groupe_scolaire_service
        self._polycope_service = polycope_service
        self._salle_service = salle_service
        self._professeur_service = professeur_service

    def add(self, cours: Cours) -> Cours:
        if not isinstance(cours, Cours):
            raise TypeError("L'objet fourni n'est pas une instance de Cours")

        try:
            return self._dao.add(cours)
        except IntegrityError:
            raise ValueError(f"Le cours id: '{cours.id}' existe déjà (contrainte d'unicité).")
    
    def add_interactive(self, matiere, date_cours, duree,
                        groupeScolaire_id, professeur_cin,
                        polycope_id, salle_id) -> Cours:
        
        groupe_scolaire = self._groupe_scolaire_service.get_by_id(groupeScolaire_id)
        professeur = self._professeur_service.get_by_id(professeur_cin)
        polycope = self._polycope_service.get_by_id(polycope_id)
        salle = self._salle_service.get_by_id(salle_id)

        cours = Cours(
            matiere=matiere,
            date_cours=date_cours,
            duree=duree,
            groupe_scolaire=groupe_scolaire,
            professeur=professeur,
            polycope=polycope,
            salle=salle
        )
        
        return self.add(cours)   
    
    def get_by_id(self, id: int) -> Cours:
        if not isinstance(id,int) or id <= 0:
            raise ValueError("L'ID doit être un entier positif non nul.")
        objet = self._dao.get_by_id(id)
        if objet is None:
            raise ValueError(f"Aucun cours trouvé avec ID: {id}.")
        return objet

    def get_all(self) -> list[Cours]:
        return self._dao.get_all()

    def update(self, cours: Cours) -> Cours:
        if not isinstance(cours, Cours):
            raise TypeError("L'objet fourni n'est pas une instance de Cours")

        self._dao.get_by_id(cours.id)
    
        try:
            return self._dao.update(cours)
        except IntegrityError:
            raise ValueError(f"Conflit lors de la mise à jour du cours {cours.id}.")
    
    def delete(self, id: int) -> bool:
        self.get_by_id(id)
        return self._dao.delete(id)
    
    def get_polycope_by_id(self, polycope_id: int):
        return self._polycope_service.get_by_id(polycope_id)

    def get_salle_by_id(self, salle_id: int):
        return self._salle_service.get_by_id(salle_id)

    def get_professeur_by_id(self, professeur_id: int):
        return self._professeur_service.get_by_id(professeur_id)
    
    def get_groupeScolaire_by_id(self, groupe_scolaire_id: int):
        return self._groupe_scolaire_service.get_by_id(groupe_scolaire_id)
    
    def get_all_polycopes(self):
        return self._polycope_service.get_all()

    def get_all_salles(self):
        return self._salle_service.get_all()

    def get_all_groupe_scolaires(self):
        return self._groupe_scolaire_service.get_all()

    def get_all_professeurs(self):
        return self._professeur_service.get_all()