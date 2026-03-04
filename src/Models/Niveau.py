from Models.entity_base import Entity
from typing import Any,List

class Niveau(Entity):
    def __init__(self,niveau: str,id = None) -> None:
        self._validate_niveau(niveau,assign=True)
        self.__id = id

    def _validate_niveau(self,niveau: str,assign: bool = True) -> None:
        if not isinstance(niveau,str) or not niveau.strip():
            raise ValueError("Le niveau ne peut pas être vide.")  
        if niveau.strip().title() not in ['S1','S2','S3','S4','S5','S6','Master1','Master2','Doctorat','Post-Doctorat']:
            raise ValueError("Le niveau n'est pas valide.")
        if assign:
            self.__niveau = niveau.strip().title()

    @property
    def niveau(self) -> str:
        return self.__niveau 
    @niveau.setter
    def niveau(self, value: str):
        self._validate_niveau(value,assign=True)  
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
            "niveau": self.__niveau
        }

    @classmethod
    def from_dict(cls, data: dict[str,Any]) -> 'Niveau':
        return cls(
            niveau=data["niveau"],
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
        run(lambda: self._validate_niveau(self.__niveau,assign=False))
        return errors

    def __str__(self) -> str:   
        return (f"Niveau:\n"
                f"{'ID':<13} => {self.__id}\n"
                f"{'Niveau':<13} => {self.__niveau}")
           
    
