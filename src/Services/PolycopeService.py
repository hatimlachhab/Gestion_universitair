from pathlib import Path

from DAOs.PolycopeDAO import PolycopeDAO
from Models.Polycope import Polycope
from Services.BaseService import BaseService
from mysql.connector import IntegrityError

from Services.FiliereService import FiliereService
from Services.NiveauService import NiveauService
from Services.ProfesseurService import ProfesseurService

class PolycopeService(BaseService):
    def __init__(self,polycope_dao: PolycopeDAO,
                 niveau_service: NiveauService,
                 filiere_service: FiliereService,
                 professeur_service: ProfesseurService
                ):
        self._dao = polycope_dao
        self._niveau_service = niveau_service 
        self._filiere_service = filiere_service
        self._professeur_service = professeur_service

    def add(self, polycope: Polycope) -> Polycope:
        if not isinstance(polycope, Polycope):
            raise TypeError("L'objet fourni n'est pas une instance de Polycope")

        try:
            return self._dao.add(polycope)
        except IntegrityError:
            raise ValueError(f"Le polycope id: '{polycope.id}' existe déjà (contrainte d'unicité).")
    
    def add_interactive(self, titre, fichier_pdf, professeur_id,
                        sommaire, niveau_id, filiere_id) -> Polycope:
        
        niveau = self._niveau_service.get_by_id(niveau_id)
        filiere = self._filiere_service.get_by_id(filiere_id)
        professeur = self._professeur_service.get_by_id(professeur_id)
        
        polycope = Polycope(
        titre=titre,
        fichier_pdf=Path(fichier_pdf),
        ecrivain=professeur,
        sommaire=sommaire,
        niveau=niveau,
        filiere=filiere
    )
        
        return self.add(polycope)    
    
    def get_by_id(self, id: int) -> Polycope:
        if not isinstance(id,int) or id <= 0:
            raise ValueError("L'ID doit être un entier positif non nul.")
        objet = self._dao.get_by_id(id)
        if objet is None:
            raise ValueError(f"Aucun polycope trouvé avec ID: {id}.")
        return objet

    def get_all(self) -> list[Polycope]:
        return self._dao.get_all()

    def update(self, polycope: Polycope) -> Polycope:
        if not isinstance(polycope, Polycope):
            raise TypeError("L'objet fourni n'est pas une instance de Polycope")

        self._dao.get_by_id(polycope.id)
    
        try:
            return self._dao.update(polycope)
        except IntegrityError:
            raise ValueError(f"Conflit lors de la mise à jour du polycope {polycope.id}.")
    
    def delete(self, id: int) -> bool:
        self.get_by_id(id)
        return self._dao.delete(id)
    
    def get_niveau_by_id(self, niveau_id: int):
        return self._niveau_service.get_by_id(niveau_id)

    def get_filiere_by_id(self, filiere_id: int):
        return self._filiere_service.get_by_id(filiere_id)

    def get_professeur_by_id(self, professeur_id: int):
        return self._professeur_service.get_by_id(professeur_id)
    
    def get_all_niveaux(self):
        return self._niveau_service.get_all()

    def get_all_filieres(self):
        return self._filiere_service.get_all()

    def get_all_professeurs(self):
        return self._professeur_service.get_all()