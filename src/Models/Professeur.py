from typing import Any, List
from Models.Departement import Departement
from Models.Specialite import Specialite
from Models.Personne import Personne
from Models.entity_base import Entity
from datetime import date, datetime

class Professeur(Personne):
    def __init__(self,cin: str,prenom: str,nom: str,date_naissance: str,email: str,telephone: str,adresse: str,departement: Departement,specialite: Specialite,date_embauche: str) -> None:
        super().__init__(cin,prenom,nom,date_naissance,email,telephone,adresse)
        self._validate_departement(departement,assign=True)
        self._validate_specialite(specialite,assign=True)
        self._validate_date_embauche(date_embauche,assign=True)

    def _validate_departement(self,departement: Departement,assign: bool = True) -> None:
        if not isinstance(departement,Departement):
            raise ValueError("Le département doit être une instance de la classe Departement.")
        errors = departement.validate()
        if errors:
            raise ValueError(f"Département invalide: {', '.join(errors)}.")
        if assign:
            self.__departement = departement
    
    def _validate_specialite(self,specialite: Specialite,assign: bool = True) -> None:
        if not isinstance(specialite,Specialite):
            raise ValueError("La spécialité doit être une instance de la classe Specialite.")
        errors = specialite.validate()
        if errors:
            raise ValueError(f"Spécialité invalide: {', '.join(errors)}")
        if assign:
            self.__specialite = specialite
    
    def _validate_date_embauche(self,date_embauche:str,assign: bool = True) -> None:
        if not isinstance(date_embauche,str) or not date_embauche.strip():
            raise ValueError("La date d'embauche ne peut pas être vide.")
        try:
            annee_travail = datetime.strptime(date_embauche,self.DATE_FORMAT).date()
        except ValueError:
            raise ValueError("La date d'embauche doit être au format AAAA-MM-JJ (ex: 2020-08-15)")
        if annee_travail > date.today():
            raise ValueError("La date d'embauche ne peut pas être dans le futur.")
        age_minimal_embauche = 25
        date_age_minimal = self.date_naissance.replace(year=self.date_naissance.year + age_minimal_embauche)
        if annee_travail < date_age_minimal:
            raise ValueError(f"L'enseignant doit avoir au moins {age_minimal_embauche} ans à la date d'embauche.")
        if assign:
            self.__date_embauche = annee_travail

    @property
    def departement(self) -> 'Departement':
        return self.__departement
    @departement.setter
    def departement(self, value: 'Departement'):
        self._validate_departement(value,assign=True)
    @property
    def specialite(self) -> 'Specialite':
        return self.__specialite
    @specialite.setter
    def specialite(self, value: 'Specialite'):
        self._validate_specialite(value,assign=True)
    @property
    def date_embauche(self) -> date:
        return self.__date_embauche  
    @date_embauche.setter
    def date_embauche(self, value: str):
        self._validate_date_embauche(value,assign=True)
    
    def to_dict(self) -> dict[str,Any]:
        dict_super = super().to_dict()
        dict_super.update({
            "departement": self.__departement.to_dict(),
            "specialite": self.__specialite.to_dict(),
            "date_embauche": self.__date_embauche.strftime(self.DATE_FORMAT)
        })
        return dict_super
    
    @classmethod
    def from_dict(cls,data: dict[str,Any]) -> 'Professeur':
        return cls(
            cin=data["cin"],
            prenom=data["prenom"],
            nom=data["nom"],
            date_naissance=data["date_naissance"],
            email=data["email"],
            telephone=data["telephone"],
            adresse=data["adresse"],
            departement=Entity._build_object(data["departement"],Departement),
            specialite=Entity._build_object(data["specialite"],Specialite),
            date_embauche=data["date_embauche"]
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
        run(lambda: super(Professeur, self).validate(fail_fast=fail_fast))
        run(lambda: self._validate_departement(self.__departement,assign=False))
        run(lambda: self._validate_specialite(self.__specialite,assign=False))
        run(lambda: self._validate_date_embauche(self.__date_embauche.strftime(self.DATE_FORMAT),assign=False))
        return errors
        
    def __str__(self) -> str:
        str_super = super().__str__()
        return(
            f"{str_super}\n"
            f"{self.departement}\n"
            f"{self.specialite}\n"
            f"{self.date_embauche.strftime(self.DATE_FORMAT)}"
        )    