from pathlib import Path
from typing import Any, List
from Models.Professeur import Professeur
from Models.Niveau import Niveau
from Models.Filiere import Filiere
from Models.entity_base import Entity
class Polycope(Entity):
    def __init__(self,titre: str,fichier_pdf: Path,ecrivain: Professeur,sommaire: str,niveau: Niveau,filiere: Filiere,id=None) -> None:
        super().__init__()
        
        self.__id = id
        self._validate_titre(titre,assign=True)
        self._validate_pdf(fichier_pdf,assign=True)
        self._validate_ecrivain(ecrivain,assign=True)
        self._validate_sommaire(sommaire,assign=True)
        self._validate_niveau(niveau,assign=True)
        self._validate_filiere(filiere,assign=True)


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
    
    def _validate_titre(self,titre: str,assign: bool = True) -> None:
        if not isinstance(titre,str) or not titre.strip():
            raise ValueError("Le titre doit être une chaîne de caractères non nulle.")
        if len(titre) > 100:
            raise ValueError("Le titre ne doit pas dépasser 100 caractères.")
        elif len(titre) <= 5:
            raise ValueError("Le titre doit comporter au moins 5 caractères.")
        if assign:
            self.__titre = titre
    
    def _validate_ecrivain(self,ecrivain: Professeur,assign: bool = True) -> None:
        if not isinstance(ecrivain,Professeur):
            raise ValueError("L'écrivain doit être une instance de la classe Professeur.")
        errors = ecrivain.validate()    
        if errors:
            raise ValueError(f"L'écrivain n'est pas valide: {', '.join(errors)}.")
        if assign:
            self.__ecrivain = ecrivain
    
    def _validate_sommaire(self,sommaire: str,assign: bool = True) -> None:
        if not isinstance(sommaire,str) or not sommaire.strip():
            raise ValueError("Le sommaire doit être une chaîne de caractères non nulle.")
        if len(sommaire) > 1000:
            raise ValueError("Le sommaire ne doit pas dépasser 1000 caractères.")
        elif len(sommaire) <= 10:
            raise ValueError("Le sommaire doit comporter au moins 10 caractères.")
        if assign:
            self.__sommaire = sommaire

    def _validate_pdf(self, fichier_pdf: Path, assign: bool = True) -> None:
        if not isinstance(fichier_pdf, Path):
            raise ValueError("Le chemin du fichier doit être une instance de pathlib.Path.")
        try:
            if not fichier_pdf.exists():
                raise ValueError("Le fichier PDF spécifié est introuvable.")
            if not fichier_pdf.is_file():
                raise ValueError("Le chemin spécifié ne correspond pas à un fichier valide.")
            if fichier_pdf.suffix.lower() != ".pdf":
                raise ValueError("Le fichier doit avoir l'extension .pdf.")
            
            size = fichier_pdf.stat().st_size
            if size == 0:
                raise ValueError("Le fichier PDF est vide.")

            with fichier_pdf.open("rb") as f:
                header = f.read(4)
                if header != b"%PDF":
                    raise ValueError("Le fichier n'est pas un PDF valide (signature incorrecte).")
        except OSError as e:
            raise ValueError(f"Erreur lors de la lecture du fichier PDF: {e}")

        if assign:
            self.__fichier_pdf = fichier_pdf

    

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
    def titre(self) -> str:
        return self.__titre
    @titre.setter
    def titre(self, value: str):
        self._validate_titre(value,assign=True)
    @property
    def ecrivain(self) -> 'Professeur':
        return self.__ecrivain
    @ecrivain.setter
    def ecrivain(self, value: 'Professeur'):    
        self._validate_ecrivain(value,assign=True)
    @property
    def fichier_pdf(self) -> Path:
        return self.__fichier_pdf
    @fichier_pdf.setter
    def fichier_pdf(self, value: Path):
        self._validate_pdf(value,assign=True)
    @property
    def sommaire(self) -> str:
        return self.__sommaire
    @sommaire.setter
    def sommaire(self, value: str):
        self._validate_sommaire(value,assign=True)
            
    
    def to_dict(self) -> dict[str,Any]:
        return {
            "id": self.__id,
            "titre": self.__titre,
            "fichier_pdf": str(self.__fichier_pdf),
            "ecrivain": self.__ecrivain.to_dict(),
            "sommaire": self.__sommaire,
            "niveau": self.__niveau.to_dict(),
            "filiere": self.__filiere.to_dict(),
        }
        
    
    @classmethod
    def from_dict(cls,data: dict[str,Any]) -> 'Polycope':
        return cls(
            titre=data["titre"],
            fichier_pdf=Path(data["fichier_pdf"]),
            ecrivain=Entity._build_object(data["ecrivain"],Professeur),
            sommaire=data["sommaire"],
            niveau=Entity._build_object(data["niveau"],Niveau),
            filiere=Entity._build_object(data["filiere"],Filiere),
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
        run(lambda: self._validate_niveau(self.__niveau,assign=False))
        run(lambda: self._validate_filiere(self.__filiere,assign=False))
        run(lambda: self._validate_titre(self.__titre,assign=False))
        run(lambda: self._validate_ecrivain(self.__ecrivain,assign=False))
        run(lambda: self._validate_pdf(self.__fichier_pdf,assign=False))
        run(lambda: self._validate_sommaire(self.__sommaire,assign=False))
        return errors
        
    def __str__(self) -> str:
        return(
            f"{'Titre':<18} => {self.__titre}\n"
            f"{'Fichier PDF':<18} => {self.__fichier_pdf}\n"
            f"{'Professeur':<18} => {self.__ecrivain.nom} {self.__ecrivain.prenom} {self.__ecrivain.cin}\n"
            f"{'Destinne au niveau':<18} => {self.__niveau}\n"
            f"{'Filiere':<18} => {self.__filiere}\n"
            f"{'Sommaire':<18} => {self.__sommaire}"
        )    