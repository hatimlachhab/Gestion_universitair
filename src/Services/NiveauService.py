from DAOs.NiveauDAO import NiveauDAO
from Models.Niveau import Niveau
from Services.BaseService import BaseService
from mysql.connector import IntegrityError

class NiveauService(BaseService):
    def __init__(self,niveau_dao: NiveauDAO | None = None):
        self._dao = niveau_dao or NiveauDAO()

    def add(self, niveau: Niveau) -> Niveau:
        if not isinstance(niveau, Niveau):
            raise TypeError("L'objet fourni n'est pas une instance de Niveau")
        try:
            return self._dao.add(niveau)
        except IntegrityError:
            raise ValueError(f"Le niveau '{niveau.niveau}' existe déjà (contrainte d'unicité).")
    
    def add_interactive(self,niveau_nom: str) -> Niveau:
        if not isinstance(niveau_nom, str) or not niveau_nom.strip():
            raise ValueError("Nom invalide.")
        niveau = Niveau(id = None, niveau=niveau_nom.strip())
        
        return self.add(niveau)    

    
    def get_by_id(self, entity_id: int) -> Niveau:
        if not isinstance(entity_id,int) or entity_id <= 0:
            raise ValueError("L'ID doit être un entier positif.")
        objet = self._dao.get_by_id(entity_id)
        if objet is None:
            raise ValueError(f"Aucun niveau trouvé avec l'ID {entity_id}.")
        return objet

    def get_all(self) -> list[Niveau]:
        return self._dao.get_all()

    def update(self, niveau: Niveau) -> Niveau:
        if not isinstance(niveau, Niveau):
            raise TypeError("L'objet fourni n'est pas une instance de Niveau")
        if niveau.id is None:
            raise ValueError("Impossible de mettre à jour un niveau sans ID.")
        existing = self._dao.get_by_id(niveau.id)
        if existing is None:
            raise ValueError(f"Aucun niveau trouvé avec l'ID {niveau.id}.")
        try:
            return self._dao.update(niveau)
        except IntegrityError:
            raise ValueError(f"Le niveau '{niveau.niveau}' existe déjà.")

    def delete(self, entity_id: int) -> bool:
        if self._dao.get_by_id(entity_id) is None:
            raise ValueError(f"Aucun niveau trouvé avec l'ID {entity_id}.")
        return self._dao.delete(entity_id)