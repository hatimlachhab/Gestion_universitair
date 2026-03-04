from DAOs.ProfesseurDAO import ProfesseurDAO
from Models.Professeur import Professeur
from Services.BaseService import BaseService
from mysql.connector import IntegrityError

from Services.DepartementService import DepartementService
from Services.SpecialiteService import SpecialiteService

class ProfesseurService(BaseService):
    def __init__(self,professeur_dao: ProfesseurDAO,
                 departement_service: DepartementService,
                 specialite_service: SpecialiteService
                ):
        self._dao = professeur_dao
        self._departement_service = departement_service 
        self._specialite_service = specialite_service

    def add(self, professeur: Professeur) -> Professeur:
        if not isinstance(professeur, Professeur):
            raise TypeError("L'objet fourni n'est pas une instance de Professeur")
        try:
            return self._dao.add(professeur)
        except IntegrityError:
            raise ValueError(f"Le professeur CIN: '{professeur.cin}' existe déjà (contrainte d'unicité).")
    
    def add_interactive(self, cin, prenom, nom, date_naissance,
                        email, telephone, adresse,
                        departement_id, specialite_id, date_embauche) -> Professeur:
        
        departement = self._departement_service.get_by_id(departement_id)
        specialite = self._specialite_service.get_by_id(specialite_id)
        
        professeur = Professeur(
        cin=cin,
        prenom=prenom,
        nom=nom,
        date_naissance=date_naissance,
        email=email,
        telephone=telephone,
        adresse=adresse,
        departement=departement,
        specialite=specialite,
        date_embauche=date_embauche
    )
        
        return self.add(professeur)    
    
    def get_by_id(self, cin: str) -> Professeur:
        if not isinstance(cin,str) or not cin.strip():
            raise ValueError("Le CIN doit être une chaîne non vide.")
        objet = self._dao.get_by_id(cin.strip())
        if objet is None:
            raise ValueError(f"Aucun professeur trouvé avec CIN: {cin}.")
        return objet

    def get_all(self) -> list[Professeur]:
        return self._dao.get_all()

    def update(self, professeur: Professeur) -> Professeur:
        if not isinstance(professeur, Professeur):
            raise TypeError("L'objet fourni n'est pas une instance de Professeur")

        self._dao.get_by_id(professeur.cin)
        
        try:
            return self._dao.update(professeur)
        except IntegrityError:
            raise ValueError(f"Conflit lors de la mise à jour du professeur {professeur.cin}.")
    
    def delete(self, cin: str) -> bool:
        self.get_by_id(cin)
        return self._dao.delete(cin)
    
    def get_departement_by_id(self, departement_id: int):
        return self._departement_service.get_by_id(departement_id)

    def get_specialite_by_id(self, specialite_id: int):
        return self._specialite_service.get_by_id(specialite_id)
    
    def get_all_departements(self):
        return self._departement_service.get_all()

    def get_all_specialites(self):
        return self._specialite_service.get_all()
