from Models.entity_base import Entity
from typing import Any, List

class Section(Entity):
    def __init__(self,section: str,id = None) -> None:
        self._validate_section(section,assign=True)
        self.__id = id

    def _validate_section(self,section: str,assign: bool = True) -> None:
        if not isinstance(section,str) or not section.strip():
            raise ValueError("La section ne peut pas être vide.")  
        if section.strip().title() not in ['A','B','C']:
            raise ValueError("La section n'est pas valide.")
        if assign:
            self.__section = section.strip().title()

    @property
    def section(self) -> str:
        return self.__section   
    @section.setter
    def section(self, value: str):
        self._validate_section(value,assign=True)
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
            "section": self.__section
        }

    @classmethod
    def from_dict(cls, data: dict[str,Any]) -> 'Section':
        return cls(
            section=data["section"],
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
        run(lambda: self._validate_section(self.__section,assign=False))
        return errors

    def __str__(self) -> str:   
        return (f"Section:\n"
                f"{'ID':<13} => {self.__id}\n"
                f"{'Section':<13} => {self.__section}")
           
    
