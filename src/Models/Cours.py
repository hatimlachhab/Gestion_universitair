from datetime import datetime,date
import re
from typing import Any, List
from Models.Professeur import Professeur
from Models.GroupeScolaire import GroupeScolaire
from Models.Polycope import Polycope
from Models.entity_base import Entity
from Models.Salle import Salle
class Cours(Entity):
    def __init__(self,matiere: str,date_cours: str,duree:str,groupe_scolaire:GroupeScolaire,professeur:Professeur,polycope:Polycope,salle:Salle,id=None) -> None:
        self.__id = id
        self._validate_matiere(matiere,assign=True)
        self._validate_date_cours(date_cours,assign=True)
        self._validate_duree(duree,assign=True)
        self._validate_groupe_scolaire(groupe_scolaire,assign=True)
        self._validate_professeur(professeur,assign=True)
        self._validate_polycope(polycope,assign=True)
        self._validate_salle(salle,assign=True)

    def _validate_matiere(self,matiere: str,assign: bool = True) -> None:
        if not isinstance(matiere,str) or not matiere.strip():
            raise ValueError("La matière doit être une chaîne de caractères non nulle.")
        if len(matiere) <= 3:
            raise ValueError("La matière doit comporter au moins 3 caractères.")
        if len(matiere) > 100:
            raise ValueError("La matière ne doit pas dépasser 100 caractères.")
        if assign:
            self.__matiere = matiere

    def _validate_date_cours(self,date_cours: str,assign: bool = True) -> None:
        if not isinstance(date_cours,str) or not date_cours.strip():
            raise ValueError("La date du cours doit être une chaîne de caractères non nulle.")
        try:
            date_valide = datetime.strptime(date_cours, "%Y-%m-%d").date()
        except ValueError:
            raise ValueError("La date du cours doit être au format AAAA-MM-JJ (ex: 2023-09-15)") 
        if assign:
            self.__date_cours = date_valide

    def _validate_duree(self,duree: str,assign: bool = True) -> None:
        if not isinstance(duree,str) or not duree.strip():
            raise ValueError("La durée du cours doit être une chaîne de caractères non nulle.")
        duree_valide = re.fullmatch(r'\d{2}:\d{2}',duree.strip())
        if not duree_valide:
            raise ValueError("La durée d'un cours doit etre au format HH:MM (ex => 01:45).")
        heures, minutes = map(int, duree_valide.group().split(':'))
        if heures < 0 or heures > 23 or minutes < 0 or minutes >= 60:
            raise ValueError("La durée d'un cours doit être un temps positif au format HH:MM.")
        if assign:
            self.__duree = duree

    def _validate_groupe_scolaire(self,groupe_scolaire: GroupeScolaire,assign: bool = True) -> None:
        if not isinstance(groupe_scolaire,GroupeScolaire):
            raise ValueError("Le groupe scolaire doit être une instance de la classe GroupeScolaire.")
        errors = groupe_scolaire.validate()
        if errors:
            raise ValueError(f"Groupe scolaire invalide: {', '.join(errors)}.")
        if assign:
            self.__groupe_scolaire = groupe_scolaire

    def _validate_professeur(self,professeur: Professeur,assign: bool = True) -> None:
        if not isinstance(professeur,Professeur):
            raise ValueError("Le professeur doit être une instance de la classe Professeur.")
        errors = professeur.validate()    
        if errors:
            raise ValueError(f"Professeur invalide: {', '.join(errors)}.")
        if assign:
            self.__professeur = professeur

    def _validate_polycope(self,polycope: Polycope,assign: bool = True) -> None:
        if not isinstance(polycope,Polycope):
            raise ValueError("Le polycope doit être une instance de la classe Polycope.")
        errors = polycope.validate()
        if errors:
            raise ValueError(f"Polycope invalide: {', '.join(errors)}.")
        if assign:
            self.__polycope = polycope

    def _validate_salle(self,salle:Salle,assign: bool = True) -> None:
        if not isinstance(salle,Salle):
            raise ValueError("La salle doit être une instance de la classe Salle.")
        errors = salle.validate()
        if errors:
            raise ValueError(f"Salle invalide : {', '.join(errors)}")
        if assign:
            self.__salle = salle

    @property
    def id(self):
        return self.__id
    @id.setter
    def id(self, value: int):
        if self.__id is not None:
            raise ValueError("L'id ne peut pas être modifié une fois défini.")
        self.__id = value
    @property
    def matiere(self) -> str:
        return self.__matiere
    @matiere.setter
    def matiere(self, value: str):
        self._validate_matiere(value,assign=True)
    @property
    def date_cours(self) -> date:
        return self.__date_cours
    @date_cours.setter
    def date_cours(self, value: str):
        self._validate_date_cours(value,assign=True)
    @property
    def duree(self) -> str:
        return self.__duree
    @duree.setter
    def duree(self, value: str):
        self._validate_duree(value,assign=True)
    @property
    def groupe_scolaire(self) -> 'GroupeScolaire':
        return self.__groupe_scolaire
    @groupe_scolaire.setter
    def groupe_scolaire(self, value: 'GroupeScolaire'):
        self._validate_groupe_scolaire(value,assign=True)
    @property
    def professeur(self) -> 'Professeur':
        return self.__professeur
    @professeur.setter
    def professeur(self, value: 'Professeur'):
        self._validate_professeur(value,assign=True)
    @property
    def polycope(self) -> 'Polycope':
        return self.__polycope
    @polycope.setter
    def polycope(self, value: 'Polycope'):
        self._validate_polycope(value,assign=True)
    @property
    def salle(self) -> 'Salle':
        return self.__salle
    @salle.setter
    def salle(self, value: 'Salle'):
        self._validate_salle(value,assign=True)
            
    
    def to_dict(self) -> dict[str,Any]:
        return {
            "id": self.__id,
            "matiere": self.__matiere,
            "date_cours": self.__date_cours.strftime("%Y-%m-%d"),
            "duree": self.__duree,
            "groupe_scolaire": self.__groupe_scolaire.to_dict(),
            "professeur": self.__professeur.to_dict(),
            "polycope": self.__polycope.to_dict(),
            "salle": self.__salle.to_dict()
        }
        
    
    @classmethod
    def from_dict(cls,data: dict[str,Any]) -> 'Cours':
        return cls(
            matiere=data["matiere"],
            date_cours=data["date_cours"],
            duree=data["duree"],
            groupe_scolaire=Entity._build_object(data["groupe_scolaire"],GroupeScolaire),
            professeur=Entity._build_object(data["professeur"],Professeur),
            polycope=Entity._build_object(data["polycope"],Polycope),
            salle=Entity._build_object(data["salle"],Salle),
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
        run(lambda: self._validate_matiere(self.__matiere,assign=False))
        run(lambda: self._validate_date_cours(self.__date_cours.strftime("%Y-%m-%d"),assign=False))
        run(lambda: self._validate_duree(self.__duree,assign=False))
        run(lambda: self._validate_groupe_scolaire(self.__groupe_scolaire,assign=False))
        run(lambda: self._validate_professeur(self.__professeur,assign=False))
        run(lambda: self._validate_polycope(self.__polycope,assign=False))
        run(lambda: self._validate_salle(self.__salle,assign=False))
        return errors
        
    def __str__(self) -> str:
        return(
            f"{'Matière':<18} => {self.__matiere}\n"
            f"{'Date du cours':<18} => {self.__date_cours.strftime('%Y-%m-%d')}\n"
            f"{'Durée':<18} => {self.__duree}\n"
            f"{'Groupe scolaire':<18} => {self.__groupe_scolaire}\n"
            f"{'Professeur':<18} => {self.__professeur.nom} {self.__professeur.prenom} {self.__professeur.cin}\n"
            f"{'Polycope':<18} => {self.__polycope.titre}\n"
            f"{'Salle':<18} => {self.__salle}"
        )    