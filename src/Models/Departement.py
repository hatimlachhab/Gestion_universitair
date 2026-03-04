from Models.entity_base import Entity
from typing import Any,List

class Departement(Entity):
    def __init__(self,nom: str,id = None) -> None:
        self._validate_nom(nom,assign=True)
        self.__id = id

    def _validate_nom(self,nom: str,assign: bool = True) -> None:
        if not isinstance(nom,str) or not nom.strip():
            raise ValueError("Le nom du département ne peut pas être vide.")  
        if len(nom.strip()) <= 2:
            raise ValueError("Le nom du département doit contenir au moins 2 caractères.")
        if assign:
            self.__nom = nom.strip().title()

    @property
    def nom(self) -> str:
        return self.__nom 
    @nom.setter
    def nom(self, value: str):
        self._validate_nom(value,assign=True)  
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
            "nom": self.__nom
        }

    @classmethod
    def from_dict(cls, data: dict[str,Any]) -> 'Departement':
        return cls(
            nom=data["nom"],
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
        run(lambda: self._validate_nom(self.__nom,assign=False))
        return errors

    def __str__(self) -> str:   
        return (f"Département:\n"
                f"{'ID':<13} => {self.__id}\n"
                f"{'Nom':<13} => {self.__nom}")
           
    
