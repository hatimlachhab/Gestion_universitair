from Models.entity_base import Entity
from typing import Any, List

class Specialite(Entity):
    def __init__(self,specialite: str,id = None) -> None:
        self._validate_specialite(specialite,assign=True)
        self.__id = id

    def _validate_specialite(self,specialite: str,assign: bool = True) -> None:
        if not isinstance(specialite,str) or not specialite.strip():
            raise ValueError("La spécialité ne peut pas être vide.")  
        if len(specialite.strip()) <= 3:
            raise ValueError("La specialite doit contenir au moins 3 caractères.")
        if assign:
            self.__specialite = specialite.strip().title()

    @property
    def specialite(self) -> str:
        return self.__specialite
    @specialite.setter
    def specialite(self, value: str):
        self._validate_specialite(value,assign=True)   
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
            "specialite": self.__specialite
        }

    @classmethod
    def from_dict(cls, data: dict[str,Any]) -> 'Specialite':
        return cls(
            specialite=data["specialite"],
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
        run(lambda: self._validate_specialite(self.__specialite,assign=False))
        return errors

    def __str__(self) -> str:   
        return (f"Specialite:\n"
                f"{'ID':<13} => {self.__id}\n"
                f"{'Specialite':<13} => {self.__specialite}")
           
    
