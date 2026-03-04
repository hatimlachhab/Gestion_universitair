from DAOs.FiliereDAO import FiliereDAO
from Models.Filiere import Filiere
from Services.BaseService import BaseService
from mysql.connector import IntegrityError

class FiliereService(BaseService):
    def __init__(self,filiere_dao: FiliereDAO | None = None):
        self._dao = filiere_dao or FiliereDAO()

    def add(self, filiere: Filiere) -> Filiere:
        if not isinstance(filiere, Filiere):
            raise TypeError("L'objet fourni n'est pas une instance de Filiere")
        try:
            return self._dao.add(filiere)
        except IntegrityError:
            raise ValueError(f"La filière '{filiere.libelle}' existe déjà (contrainte d'unicité).")
    
    def add_interactive(self,filiere_libelle: str) -> Filiere:
        if not isinstance(filiere_libelle, str) or not filiere_libelle.strip():
            raise ValueError("Libellé invalide.")
        filiere = Filiere(id = None, libelle=filiere_libelle.strip())
        
        return self.add(filiere)    

    
    def get_by_id(self, entity_id: int) -> Filiere:
        if not isinstance(entity_id,int) or entity_id <= 0:
            raise ValueError("L'ID doit être un entier positif.")
        objet = self._dao.get_by_id(entity_id)
        if objet is None:
            raise ValueError(f"Aucune filière trouvée avec l'ID {entity_id}.")
        return objet

    def get_all(self) -> list[Filiere]:
        return self._dao.get_all()

    def update(self, filiere: Filiere) -> Filiere:
        if not isinstance(filiere, Filiere):
            raise TypeError("L'objet fourni n'est pas une instance de Filiere")
        if filiere.id is None:
            raise ValueError("Impossible de mettre à jour une filière sans ID.")
        existing = self._dao.get_by_id(filiere.id)
        if existing is None:
            raise ValueError(f"Aucune filière trouvée avec l'ID {filiere.id}.")
        try:
            return self._dao.update(filiere)
        except IntegrityError:
            raise ValueError(f"La filière '{filiere.libelle}' existe déjà.")

    def delete(self, entity_id: int) -> bool:
        if self._dao.get_by_id(entity_id) is None:
            raise ValueError(f"Aucune filière trouvée avec l'ID {entity_id}.")
        return self._dao.delete(entity_id)