from DAOs.SpecialiteDAO import SpecialiteDAO
from Models.Specialite import Specialite
from Services.BaseService import BaseService
from mysql.connector import IntegrityError

class SpecialiteService(BaseService):
    def __init__(self,specialite_dao: SpecialiteDAO | None = None):
        self._dao = specialite_dao or SpecialiteDAO()

    def add(self, specialite: Specialite) -> Specialite:
        if not isinstance(specialite, Specialite):
            raise TypeError("L'objet fourni n'est pas une instance de Specialite")
        try:
            return self._dao.add(specialite)
        except IntegrityError:
            raise ValueError(f"La spécialité '{specialite.specialite}' existe déjà (contrainte d'unicité).")
    
    def add_interactive(self,specialite_nom: str) -> Specialite:
        if not isinstance(specialite_nom, str) or not specialite_nom.strip():
            raise ValueError("Nom invalide.")
        specialite = Specialite(id = None, specialite=specialite_nom.strip())
        
        return self.add(specialite)    

    
    def get_by_id(self, entity_id: int) -> Specialite:
        if not isinstance(entity_id,int) or entity_id <= 0:
            raise ValueError("L'ID doit être un entier positif.")
        objet = self._dao.get_by_id(entity_id)
        if objet is None:
            raise ValueError(f"Aucune spécialité trouvée avec l'ID {entity_id}.")
        return objet

    def get_all(self) -> list[Specialite]:
        return self._dao.get_all()

    def update(self, specialite: Specialite) -> Specialite:
        if not isinstance(specialite, Specialite):
            raise TypeError("L'objet fourni n'est pas une instance de Specialite")
        if specialite.id is None:
            raise ValueError("Impossible de mettre à jour une spécialité sans ID.")
        self._dao.get_by_id(specialite.id)
        try:
            return self._dao.update(specialite)
        except IntegrityError:
            raise ValueError(f"La spécialité '{specialite.specialite}' existe déjà.")

    def delete(self, entity_id: int) -> bool:
        self._dao.get_by_id(entity_id) 
        return self._dao.delete(entity_id)