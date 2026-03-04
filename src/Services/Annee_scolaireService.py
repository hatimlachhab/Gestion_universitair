from DAOs.Annee_scolaireDAO import Annee_ScolaireDAO
from Models.Annee_Scolaire import Annee_Scolaire
from Services.BaseService import BaseService
from mysql.connector import IntegrityError

class Annee_scolaireService(BaseService):
    def __init__(self,annee_scolaire_dao: Annee_ScolaireDAO | None = None):
        self._dao = annee_scolaire_dao or Annee_ScolaireDAO()

    def add(self, annee_scolaire: Annee_Scolaire) -> Annee_Scolaire:
        if not isinstance(annee_scolaire, Annee_Scolaire):
            raise TypeError("L'objet fourni n'est pas une instance de Annee_Scolaire")
        try:
            return self._dao.add(annee_scolaire)
        except IntegrityError:
            raise ValueError(f"L'année scolaire '{annee_scolaire.annee_scolaire}' existe déjà (contrainte d'unicité).")
    
    def add_interactive(self, annee_scolaire_str: str) -> Annee_Scolaire:
        if not isinstance(annee_scolaire_str, str) or not annee_scolaire_str.strip():
            raise ValueError("Nom invalide.")
        annee_scolaire = Annee_Scolaire(id = None, annee_scolaire=annee_scolaire_str.strip())
        
        return self.add(annee_scolaire)    

    
    def get_by_id(self, entity_id: int) -> Annee_Scolaire:
        if not isinstance(entity_id,int) or entity_id <= 0:
            raise ValueError("L'ID doit être un entier positif.")
        objet = self._dao.get_by_id(entity_id)
        if objet is None:
            raise ValueError(f"Aucune année scolaire trouvée avec l'ID {entity_id}.")
        return objet

    def get_all(self) -> list[Annee_Scolaire]:
        return self._dao.get_all()

    def update(self, annee_scolaire: Annee_Scolaire) -> Annee_Scolaire:
        if not isinstance(annee_scolaire, Annee_Scolaire):
            raise TypeError("L'objet fourni n'est pas une instance de Annee_Scolaire")
        if annee_scolaire.id is None:
            raise ValueError("Impossible de mettre à jour une année scolaire sans ID.")
        self._dao.get_by_id(annee_scolaire.id)
        try:
            return self._dao.update(annee_scolaire)
        except IntegrityError:
            raise ValueError(f"L'année scolaire '{annee_scolaire.annee_scolaire}' existe déjà.")

    def delete(self, entity_id: int) -> bool:
        self._dao.get_by_id(entity_id)
        return self._dao.delete(entity_id)