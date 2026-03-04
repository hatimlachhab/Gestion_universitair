import re
from Models.entity_base import Entity
from typing import Any,List

class Groupe(Entity):
    def __init__(self,groupe: str,id = None) -> None:
        self._validate_groupe(groupe,assign=True)
        self.__id = id

    def _validate_groupe(self,groupe: str,assign: bool = True) -> None:
        if not isinstance(groupe,str) or not groupe.strip():
            raise ValueError("Le nom du groupe ne peut pas être vide.")  
        if not re.fullmatch(r'^[0-9]$',groupe.strip()):
            raise ValueError("Le nom du groupe doit contenir un seul numero.")
        if assign:
            self.__groupe = groupe.strip().title()

    @property
    def groupe(self) -> str:
        return self.__groupe 
    @groupe.setter
    def groupe(self, value: str):
        self._validate_groupe(value,assign=True)  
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
            "groupe": self.__groupe
        }

    @classmethod
    def from_dict(cls, data: dict[str,Any]) -> 'Groupe':
        return cls(
            groupe=data["groupe"],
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
        run(lambda: self._validate_groupe(self.__groupe,assign=False))
        return errors

    def __str__(self) -> str:   
        return (f"Groupe:\n"
                f"{'ID':<13} => {self.__id}\n"
                f"{'Groupe':<13} => {self.__groupe}")
           
    
