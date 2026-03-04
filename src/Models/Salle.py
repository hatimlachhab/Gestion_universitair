from Models.entity_base import Entity
from Models.Departement import Departement
from typing import Any, List

class Salle(Entity):
    def __init__(self,N_salle: int,departement: Departement,id = None) -> None:
        self.__id = id
        self._validate_salle(N_salle,assign=True)
        self._validate_departement(departement,assign=True)

    def _validate_salle(self,N_salle: int,assign: bool = True) -> None:
        if not isinstance(N_salle,int):
            raise ValueError("Le numéro de salle doit être un entier.")
        if N_salle <= 0:
            raise ValueError("Le numéro de salle doit être positif.")
        if assign:
            self.__N_salle = N_salle

    def _validate_departement(self,departement: Departement,assign: bool = True) -> None:
        if not isinstance(departement,Departement):
            raise ValueError("Le département doit être une instance de la classe Departement.")
        errors = departement.validate()
        if errors:
            raise ValueError(f"Département invalide: {', '.join(errors)}.")
        if assign:
            self.__departement = departement

    @property
    def id(self) -> int:
        return self.__id
    @id.setter
    def id(self, value: int):
        if self.__id is not None:
            raise ValueError("L'id ne peut pas être modifié une fois défini.")
        self.__id = value
    @property
    def N_salle(self) -> int:
        return self.__N_salle 
    @N_salle.setter
    def N_salle(self, value: int):
        self._validate_salle(value,assign=True)  
    @property
    def departement(self) -> Departement:
        return self.__departement
    @departement.setter
    def departement(self, value: Departement):
        self._validate_departement(value,assign=True)

    def to_dict(self) -> dict[str,Any]:
        return {
            "id": self.__id,
            "N_salle": self.__N_salle,
            "departement": self.__departement.to_dict()
        }

    @classmethod
    def from_dict(cls, data: dict[str,Any]) -> 'Salle':
        return cls(
            N_salle=data["N_salle"],
            departement=Departement.from_dict(data["departement"]),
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
        run(lambda: self._validate_salle(self.__N_salle,assign=False))
        run(lambda: self._validate_departement(self.__departement,assign=False))
        
        return errors

    def __str__(self) -> str:   
        return (f"Salle:\n"
                f"{'ID':<13} => {self.__id}\n"
                f"{'N_salle':<13} => {self.__N_salle}\n"
                f"{'Departement':<13} => {self.__departement.id}")
           
    
