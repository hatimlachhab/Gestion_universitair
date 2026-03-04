import re 
from datetime import date,datetime
from typing import Any, List
from Models.entity_base import Entity

class Personne(Entity):
    RE_EMAIL = r"^[A-Za-z0-9._-]+@[A-Za-z0-9.-]+\.[a-z]{2,}(?:\.[a-z]{2,})*$"
    RE_TELEPHONE = r"\+?\d{10,15}"
    RE_CIN = r"^[A-Z]{1,2}\d{5,6}$"
    DATE_FORMAT = "%Y-%m-%d"
    
    def __init__(self,cin: str,prenom: str,nom: str,date_naissance:str,email:str,telephone:str,adresse:str) -> None:
        self._validate_and_initialise(cin,prenom,nom,date_naissance,email,telephone,adresse)
    
    def _validate_and_initialise(self,cin,prenom,nom,date_naissance,email,telephone,adresse) -> None:
        self._validate_cin(cin,assign=True)
        self._validate_name(prenom,"prénom",assign=True)
        self._validate_name(nom,"nom",assign=True)
        self._validate_date_naissance(date_naissance,assign=True)
        self._validate_email(email,assign=True)
        self._validate_telephone(telephone,assign=True)
        self._validate_adresse(adresse,assign=True)

    def _validate_cin(self,cin: str,assign: bool = True) -> None:
        if not isinstance(cin,str) or not cin.strip():
            raise ValueError("Le CIN ne peut pas être vide.")
        if not re.fullmatch(self.RE_CIN,cin.strip().upper()):
            raise ValueError("Le format du CIN est invalide.")
        if assign:
            self.__cin = cin.strip().upper()
    
    def _validate_name(self,name: str,champ: str,assign: bool = True) -> None:
        if not isinstance(name,str) or not name.strip():
            raise ValueError(f"Le {champ} ne peut pas être vide.")
        if assign:
            value = name.strip().title()
            if champ == "prénom":
                self.__prenom = value
            elif champ == "nom":
                self.__nom = value
            else: 
                raise ValueError("Champ inconnu")
    
    def _validate_date_naissance(self,date_naissance: str,assign: bool = True) -> None:
        if not isinstance(date_naissance,str) or not date_naissance.strip():
            raise ValueError("La date de naissance ne peut pas être vide.")
        try:
            birth_date = datetime.strptime(date_naissance.strip(),self.DATE_FORMAT).date()
        except ValueError:
            raise ValueError("Le format de la date de naissance est invalide. Utilisez YYYY-MM-DD.")
        if birth_date >= date.today():
            raise ValueError("La date de naissance doit être dans le passé.")
        if assign:
            self.__date_naissance = birth_date

    def _validate_email(self,email: str,assign: bool = True) -> None:
        if not isinstance(email,str) or not email.strip():
            raise ValueError("L'email ne peut pas être vide.")
        if not re.fullmatch(self.RE_EMAIL,email.strip()):
            raise ValueError("Le format de l'email est invalide.")
        if assign:
            self.__email = email.strip().lower()

    def _validate_telephone(self,telephone: str,assign: bool = True) -> None:
        if not isinstance(telephone,str) or not telephone.strip():
            raise ValueError("Le numéro de téléphone ne peut pas être vide.")
        phone_clean = re.sub(r'[\s\-\)\(]','',telephone)
        if not re.fullmatch(self.RE_TELEPHONE,phone_clean):
            raise ValueError("Le format du numéro de téléphone est invalide.")
        if assign:
            self.__telephone = phone_clean

    def _validate_adresse(self,adresse: str,assign: bool = True) -> None:
        if not isinstance(adresse,str) or not adresse.strip():
            raise ValueError("L'adresse ne peut pas être vide.")
        if assign:
            self.__adresse = adresse.strip().upper()
    
    def _calculate_age(self,) -> int:
        today = date.today()
        age = today.year - self.date_naissance.year
        if (today.month, today.day) < (self.date_naissance.month, self.date_naissance.day):
            age -= 1
        return age
    
    @property
    def cin(self) -> str:
        return self.__cin
    @cin.setter
    def cin(self, value: str):
        self._validate_cin(value,assign=True)
    @property
    def prenom(self) -> str:
        return self.__prenom
    @prenom.setter
    def prenom(self, value: str):
        self._validate_name(value,"prénom",assign=True)
    @property
    def nom(self) -> str:
        return self.__nom
    @nom.setter
    def nom(self, value: str):
        self._validate_name(value,"nom",assign=True)
    @property
    def date_naissance(self) -> date:
        return self.__date_naissance
    @date_naissance.setter
    def date_naissance(self, value: str):
        self._validate_date_naissance(value,assign=True)
    @property
    def email(self) -> str:
        return self.__email
    @email.setter
    def email(self, value: str):
        self._validate_email(value,assign=True)
    @property
    def telephone(self) -> str:
        return self.__telephone
    @telephone.setter
    def telephone(self, value: str):
        self._validate_telephone(value,assign=True)
    @property
    def adresse(self) -> str:
        return self.__adresse
    @adresse.setter
    def adresse(self, value: str):
        self._validate_adresse(value,assign=True)
    @property
    def age(self) -> int:
        return self._calculate_age()
    
    def to_dict(self) -> dict[str,Any]:
        return {
            "cin": self.__cin,
            "prenom": self.__prenom,
            "nom": self.__nom,
            "date_naissance": self.__date_naissance.strftime(self.DATE_FORMAT),
            "email": self.__email,
            "telephone": self.__telephone,
            "adresse": self.__adresse
        }

    @classmethod
    def from_dict(cls, data: dict[str,Any]) -> 'Personne':
        return cls(
            cin=data["cin"],
            prenom=data["prenom"],
            nom=data["nom"],
            date_naissance=data["date_naissance"],
            email=data["email"],
            telephone=data["telephone"],
            adresse=data["adresse"]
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
        run(lambda: self._validate_cin(self.__cin,assign=False))
        run(lambda: self._validate_name(self.__prenom,"prénom",assign=False))
        run(lambda: self._validate_name(self.__nom,"nom",assign=False)) 
        run(lambda: self._validate_date_naissance(self.__date_naissance.strftime(self.DATE_FORMAT),assign=False))
        run(lambda: self._validate_email(self.__email,assign=False))
        run(lambda: self._validate_telephone(self.__telephone,assign=False))
        run(lambda: self._validate_adresse(self.__adresse,assign=False))
        return errors
     
    def __str__(self) -> str:
        type_person = self.__class__.__name__
        if type_person == "Etudiant":
            role = "Étudiant"
        elif type_person == "Professeur":
            role = "Professeur"
        else:
            role = "Personne"
        return (f"{'CIN':<13} => {self.__cin}\n"
                f"{role:<13} => {self.__nom} {self.__prenom}\n"
                f"{'D.Naissance':<13} => {self.__date_naissance}\n"
                f"{'Age':<13} => {self.age}\n"
                f"{'Email':<13} => {self.__email}\n"
                f"{'Téléphone':<13} => {self.__telephone}\n"
                f"{'adresse':<13} => {self.__adresse}")  