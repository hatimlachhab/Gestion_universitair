from typing import Any, List
from Models.Niveau import Niveau
from Models.Filiere import Filiere
from Models.GroupeScolaire import GroupeScolaire
from Models.Personne import Personne
from Models.entity_base import Entity
class Etudiant(Personne):
    def __init__(self,cin: str,prenom: str,nom: str,date_naissance: str,email: str,telephone: str,adresse: str,niveau: Niveau,filiere: Filiere,groupe_scolaire: GroupeScolaire) -> None:
        super().__init__(cin,prenom,nom,date_naissance,email,telephone,adresse)
        self._validate_niveau(niveau,assign=True)
        self._validate_filiere(filiere,assign=True)
        self._validate_groupe_scolaire(groupe_scolaire,assign=True)

    def _validate_filiere(self,filiere: Filiere,assign: bool = True) -> None:
        if not isinstance(filiere,Filiere):
            raise ValueError("La filière doit être une instance de la classe Filiere.")
        errors = filiere.validate()
        if errors:
            raise ValueError(f"Filière invalide: {', '.join(errors)}.")
        if assign:
            self.__filiere = filiere
    
    def _validate_niveau(self,niveau: Niveau,assign: bool = True) -> None:
        if not isinstance(niveau,Niveau):
            raise ValueError("Le niveau doit être une instance de la classe Niveau.")
        errors = niveau.validate()
        if errors:
            raise ValueError(f"Niveau invalide: {', '.join(errors)}.")
        if assign:
            self.__niveau = niveau
    
    def _validate_groupe_scolaire(self,groupe_scolaire: GroupeScolaire,assign: bool = True) -> None:
        if not isinstance(groupe_scolaire,GroupeScolaire):
            raise ValueError("Le groupe scolaire doit être une instance de la classe GroupeScolaire.")
        errors = groupe_scolaire.validate()
        if errors:
            raise ValueError(f"Groupe scolaire invalide: {', '.join(errors)}.")
        if assign:
            self.__groupe_scolaire = groupe_scolaire

    @property
    def filiere(self) -> 'Filiere':
        return self.__filiere
    @filiere.setter
    def filiere(self, value: 'Filiere'):
        self._validate_filiere(value,assign=True)
    @property
    def niveau(self) -> 'Niveau':
        return self.__niveau
    @niveau.setter
    def niveau(self, value: 'Niveau'):
        self._validate_niveau(value,assign=True)
    @property
    def groupe_scolaire(self) -> 'GroupeScolaire':
        return self.__groupe_scolaire   
    @groupe_scolaire.setter
    def groupe_scolaire(self, value: 'GroupeScolaire'):
        self._validate_groupe_scolaire(value,assign=True)     
    
    def to_dict(self) -> dict[str,Any]:
        dict_super = super().to_dict()
        dict_super.update({
            "filiere": self.__filiere.to_dict(),
            "niveau": self.__niveau.to_dict(),
            "groupe_scolaire": self.__groupe_scolaire.to_dict()
        })
        return dict_super
    
    @classmethod
    def from_dict(cls,data: dict[str,Any]) -> 'Etudiant':
        return cls(
            cin=data["cin"],
            prenom=data["prenom"],
            nom=data["nom"],
            date_naissance=data["date_naissance"],
            email=data["email"],
            telephone=data["telephone"],
            adresse=data["adresse"],
            niveau=Entity._build_object(data["niveau"],Niveau),
            filiere=Entity._build_object(data["filiere"],Filiere),
            groupe_scolaire=Entity._build_object(data["groupe_scolaire"],GroupeScolaire)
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
        run(lambda: super().validate(fail_fast=fail_fast))
        run(lambda: self._validate_niveau(self.__niveau,assign=False))
        run(lambda: self._validate_filiere(self.__filiere,assign=False))
        run(lambda: self._validate_groupe_scolaire(self.__groupe_scolaire,assign=False))
        return errors
        
    def __str__(self) -> str:
        str_super = super().__str__()
        return(
            f"{str_super}\n"
            f"{self.niveau}\n"
            f"{self.filiere}\n"
            f"{self.groupe_scolaire}"
        )    