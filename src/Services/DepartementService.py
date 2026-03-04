from DAOs.DepartementDAO import DepartementDAO
from Models.Departement import Departement
from Services.BaseService import BaseService
from mysql.connector import IntegrityError

class DepartementService(BaseService):
    def __init__(self,departement_dao: DepartementDAO | None = None):
        self._dao = departement_dao or DepartementDAO()

    def add(self, departement: Departement) -> Departement:
        if not isinstance(departement, Departement):
            raise TypeError("L'objet fourni n'est pas une instance de Departement")
        try:
            return self._dao.add(departement)
        except IntegrityError:
            raise ValueError(f"Le département '{departement.nom}' existe déjà (contrainte d'unicité).")
    
    def add_interactive(self,departement_nom: str) -> Departement:
        if not isinstance(departement_nom, str) or not departement_nom.strip():
            raise ValueError("Nom invalide.")
        departement = Departement(id = None, nom=departement_nom.strip())
        
        return self.add(departement)    

    
    def get_by_id(self, entity_id: int) -> Departement:
        if not isinstance(entity_id,int) or entity_id <= 0:
            raise ValueError("L'ID doit être un entier positif.")
        objet = self._dao.get_by_id(entity_id)
        if objet is None:
            raise ValueError(f"Aucun département trouvé avec l'ID {entity_id}.")
        return objet

    def get_all(self) -> list[Departement]:
        return self._dao.get_all()

    def update(self, departement: Departement) -> Departement:
        if not isinstance(departement, Departement):
            raise TypeError("L'objet fourni n'est pas une instance de Departement")
        if departement.id is None:
            raise ValueError("Impossible de mettre à jour un département sans ID.")
        self._dao.get_by_id(departement.id)
        try:
            return self._dao.update(departement)
        except IntegrityError:
            raise ValueError(f"Le département '{departement.nom}' existe déjà.")

    def delete(self, entity_id: int) -> bool:
        self._dao.get_by_id(entity_id) 
        return self._dao.delete(entity_id)