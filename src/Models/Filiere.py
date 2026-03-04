from Models.entity_base import Entity
from typing import Any,List

class Filiere(Entity):
    def __init__(self,libelle: str,id = None) -> None:
        self._validate_libelle(libelle,assign=True)
        self.__id = id

    def _validate_libelle(self,libelle: str,assign: bool = True) -> None:
        if not isinstance(libelle,str) or not libelle.strip():
            raise ValueError("Le libellé de la filière ne peut pas être vide.")  
        if len(libelle.strip()) <= 2:
            raise ValueError("Le libellé de la filière doit contenir au moins 2 caractères.")
        if assign:
            self.__libelle = libelle.strip().title()

    @property
    def libelle(self) -> str:
        return self.__libelle 
    @libelle.setter
    def libelle(self, value: str):
        self._validate_libelle(value,assign=True)  
    @property
    def id(self) -> int:
        return self.__id 
    @id.setter
    def id(self, value: int):
        if self.__id is not None:
            raise ValueError("L'id ne peut pas être modifié une fois défini.")
        self.__id = value

    def to_dict(self) -> dict[str,Any]:
        return {
            "id": self.__id,
            "libelle": self.__libelle
        }

    @classmethod
    def from_dict(cls, data: dict[str,Any]) -> 'Filiere':
        return cls(
            libelle=data["libelle"],
            id=data.get("id")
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
        run(lambda: self._validate_libelle(self.__libelle,assign=False))
        return errors

    def __str__(self) -> str:   
        return (f"Filière:\n"
                f"{'ID':<13} => {self.__id}\n"
                f"{'Libellé':<13} => {self.__libelle}")
           
    
