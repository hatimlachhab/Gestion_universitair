from DAOs.GroupeDAO import GroupeDAO
from Models.Groupe import Groupe
from Services.BaseService import BaseService
from mysql.connector import IntegrityError

class GroupeService(BaseService):
    def __init__(self,groupe_dao: GroupeDAO | None = None):
        self._dao = groupe_dao or GroupeDAO()

    def add(self, groupe: Groupe) -> Groupe:
        if not isinstance(groupe, Groupe):
            raise TypeError("L'objet fourni n'est pas une instance de Groupe")
        try:
            return self._dao.add(groupe)
        except IntegrityError:
            raise ValueError(f"Le groupe '{groupe.groupe}' existe déjà (contrainte d'unicité).")
    
    def add_interactive(self,groupe_nom: str) -> Groupe:
        if not isinstance(groupe_nom, str) or not groupe_nom.strip():
            raise ValueError("Nom invalide.")
        groupe = Groupe(id = None, groupe=groupe_nom.strip())
        
        return self.add(groupe)    

    
    def get_by_id(self, entity_id: int) -> Groupe:
        if not isinstance(entity_id,int) or entity_id <= 0:
            raise ValueError("L'ID doit être un entier positif.")
        objet = self._dao.get_by_id(entity_id)
        if objet is None:
            raise ValueError(f"Aucun groupe trouvé avec l'ID {entity_id}.")
        return objet

    def get_all(self) -> list[Groupe]:
        return self._dao.get_all()

    def update(self, groupe: Groupe) -> Groupe:
        if not isinstance(groupe, Groupe):
            raise TypeError("L'objet fourni n'est pas une instance de Groupe")
        if groupe.id is None:
            raise ValueError("Impossible de mettre à jour un groupe sans ID.")
        existing = self._dao.get_by_id(groupe.id)
        if existing is None:
            raise ValueError(f"Aucun groupe trouvé avec l'ID {groupe.id}.")
        try:
            return self._dao.update(groupe)
        except IntegrityError:
            raise ValueError(f"Le groupe '{groupe.groupe}' existe déjà.")

    def delete(self, entity_id: int) -> bool:
        if self._dao.get_by_id(entity_id) is None:
            raise ValueError(f"Aucun groupe trouvé avec l'ID {entity_id}.")
        return self._dao.delete(entity_id)