from typing import Any, List
from Models.Annee_Scolaire import Annee_Scolaire 
from Models.Groupe import Groupe
from Models.Section import Section
from Models.Niveau import Niveau
from Models.Filiere import Filiere
from Models.entity_base import Entity
class GroupeScolaire(Entity):
    def __init__(self,niveau: Niveau,filiere: Filiere,section: Section,groupe: Groupe,annee_scolaire:Annee_Scolaire, id=None) -> None:
        self.__id = id
        self._validate_niveau(niveau,assign=True)
        self._validate_filiere(filiere,assign=True)
        self._validate_section(section,assign=True)
        self._validate_groupe(groupe,assign=True)
        self._validate_annee_scolaire(annee_scolaire,assign=True)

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
    
    def _validate_section(self,section: Section,assign: bool = True) -> None:
        if not isinstance(section,Section):
            raise ValueError("La section doit être une instance de la classe Section.")
        errors = section.validate()
        if errors:
            raise ValueError(f"Section invalide: {', '.join(errors)}.")
        if assign:
            self.__section = section
    
    def _validate_groupe(self,groupe: Groupe,assign: bool = True) -> None:
        if not isinstance(groupe,Groupe):
            raise ValueError("Le groupe doit être une instance de la classe Groupe.")
        errors = groupe.validate()
        if errors:
            raise ValueError(f"Groupe invalide: {', '.join(errors)}.")
        if assign:
            self.__groupe = groupe
    
    def _validate_annee_scolaire(self,annee_scolaire: Annee_Scolaire,assign: bool = True) -> None:
        if not isinstance(annee_scolaire,Annee_Scolaire):
            raise ValueError("L'année scolaire doit être une instance de la classe Annee_scolaire.")
        errors = annee_scolaire.validate()
        if errors:
            raise ValueError(f"Année scolaire invalide: {', '.join(errors)}.")
        if assign:
            self.__annee_scolaire = annee_scolaire
    
            
    @property
    def id(self):
        return self.__id
    @id.setter
    def id(self, value: int):
        if self.__id is not None:
            raise ValueError("L'id ne peut pas être modifié une fois défini.")
        self.__id = value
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
    def section(self) -> 'Section':
        return self.__section
    @section.setter
    def section(self, value: 'Section'):
        self._validate_section(value,assign=True)
    @property
    def groupe(self) -> 'Groupe':
        return self.__groupe
    @groupe.setter
    def groupe(self, value: 'Groupe'):
        self._validate_groupe(value,assign=True)
    @property
    def annee_scolaire(self) -> 'Annee_Scolaire':
        return self.__annee_scolaire
    @annee_scolaire.setter
    def annee_scolaire(self, value: 'Annee_Scolaire'):
        self._validate_annee_scolaire(value,assign=True)
            
    
    def to_dict(self) -> dict[str,Any]:
        return {
            "id": self.__id,
            "niveau": self.__niveau.to_dict(),
            "filiere": self.__filiere.to_dict(),
            "section": self.__section.to_dict(),
            "groupe": self.__groupe.to_dict(),
            "annee_scolaire": self.__annee_scolaire.to_dict()
        }
        
    
    @classmethod
    def from_dict(cls,data: dict[str,Any]) -> 'GroupeScolaire':
        return cls(
            niveau=Entity._build_object(data["niveau"],Niveau),
            filiere=Entity._build_object(data["filiere"],Filiere),
            section=Entity._build_object(data["section"],Section),
            groupe=Entity._build_object(data["groupe"],Groupe),
            annee_scolaire=Entity._build_object(data["annee_scolaire"],Annee_Scolaire),
            id = data.get("id")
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
        run(lambda: self._validate_niveau(self.niveau,assign=False))
        run(lambda: self._validate_filiere(self.filiere,assign=False))
        run(lambda: self._validate_section(self.section,assign=False))
        run(lambda: self._validate_groupe(self.groupe,assign=False))
        run(lambda: self._validate_annee_scolaire(self.annee_scolaire,assign=False))
        return errors
        
    def __str__(self) -> str:
        return(
            f"{self.niveau}\n"
            f"{self.filiere}\n"
            f"{self.section}\n"
            f"{self.groupe}\n"
            f"{self.annee_scolaire}\n"
        )    