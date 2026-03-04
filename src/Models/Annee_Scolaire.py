import re
from .entity_base import Entity
from typing import Any,List

class Annee_Scolaire(Entity):
    ANNEE_SCOLAIRE_FORMAT = r'^\d{4}/\d{4}$'

    def __init__(self, annee_scolaire: str, id= None):
        self.__id = id 
        self._validate_annee_scolaire(annee_scolaire,assign=True)
    
    def _validate_annee_scolaire(self,annee_scolaire: str,assign: bool = True) -> None:
        if not isinstance(annee_scolaire, str) or not annee_scolaire.strip():
            raise ValueError("L'année scolaire doit être une chaîne de caractères non nulle.")
        if not re.fullmatch(self.ANNEE_SCOLAIRE_FORMAT,annee_scolaire):
            raise ValueError("L'année scolaire doit être a cette format 'YYYY/YYYY' exemple: '2025/2026'.")
        debut, fin = map(int, annee_scolaire.strip().split('/'))
        if fin != debut + 1:
            raise ValueError("L'année scolaire doit représenter deux années consécutives (ex: 2025/2026).")
        if assign:
            self.__annee_scolaire = str(annee_scolaire).strip()
        
    @property
    def id(self):
        return self.__id
    @id.setter
    def id(self, value: int):
        if self.__id is not None:
            raise ValueError("L'id ne peut pas être modifié une fois défini.")
        self.__id = value
    @property
    def annee_scolaire(self):
        return self.__annee_scolaire
    @annee_scolaire.setter
    def annee_scolaire(self, value: str):
        self._validate_annee_scolaire(value,assign=True)
    
    def to_dict(self) -> dict[str, Any]:
        return {
            "id": self.__id,
            "annee_scolaire": self.__annee_scolaire
        }
    
    @classmethod
    def from_dict(cls,data: dict[str, Any]) -> 'Annee_Scolaire':
        return cls(
            id = data.get("id"),
            annee_scolaire = data["annee_scolaire"]
        )
    
    def validate(self,fail_fast: bool = False) -> List[str]:
        errors = []
        def run(check_func):
            try:
                check_func()
            except ValueError as e:
                if fail_fast:
                    raise
                errors.append(str(e))
        run(lambda: self._validate_annee_scolaire(self.__annee_scolaire,assign=False))
        return errors
        
    def __str__(self):
        return (
            f"{'ID':<15} => {self.__id}\n"
            f"{'annee_scolaire'<15} => {self.__annee_scolaire}"
        )   




