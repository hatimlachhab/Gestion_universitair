from DAOs.EtudiantDAO import EtudiantDAO
from Models.Etudiant import Etudiant
from Services.BaseService import BaseService
from mysql.connector import IntegrityError

from Services.FiliereService import FiliereService
from Services.NiveauService import NiveauService
from Services.Groupe_ScolaireService import Groupe_ScolaireService

class EtudiantService(BaseService):
    def __init__(self,etudiant_dao: EtudiantDAO,
                 niveau_service: NiveauService,
                 filiere_service: FiliereService,
                 groupe_scolaire_service: Groupe_ScolaireService
                ):
        self._dao = etudiant_dao
        self._niveau_service = niveau_service 
        self._filiere_service = filiere_service
        self._groupe_scolaire_service = groupe_scolaire_service

    def add(self, etudiant: Etudiant) -> Etudiant:
        if not isinstance(etudiant, Etudiant):
            raise TypeError("L'objet fourni n'est pas une instance de Etudiant")
        
        total = self._dao.count_by_groupe(etudiant.groupe_scolaire.id)
        if total >= 100:
            raise ValueError("Ce groupe scolaire est complet (100 étudiants max).")
        try:
            return self._dao.add(etudiant)
        except IntegrityError:
            raise ValueError(f"L'étudiant CIN: '{etudiant.cin}' existe déjà (contrainte d'unicité).")
        
    def count_students_by_groupe(self, groupe_scolaire_id: int) -> int:
        return self._dao.count_by_groupe(groupe_scolaire_id)    
    
    def add_interactive(self, cin, prenom, nom, date_naissance,
                        email, telephone, adresse,
                        niveau_id, filiere_id, groupe_scolaire_id) -> Etudiant:
        
        niveau = self._niveau_service.get_by_id(niveau_id)
        filiere = self._filiere_service.get_by_id(filiere_id)
        groupe_scolaire = self._groupe_scolaire_service.get_by_id(groupe_scolaire_id)
        
        etudiant = Etudiant(
        cin=cin,
        prenom=prenom,
        nom=nom,
        date_naissance=date_naissance,
        email=email,
        telephone=telephone,
        adresse=adresse,
        niveau=niveau,
        filiere=filiere,
        groupe_scolaire=groupe_scolaire
    )
        
        return self.add(etudiant)    
    
    def get_by_id(self, cin: str) -> Etudiant:
        if not isinstance(cin,str) or not cin.strip():
            raise ValueError("Le CIN doit être une chaîne non vide.")
        objet = self._dao.get_by_id(cin.strip())
        if objet is None:
            raise ValueError(f"Aucun étudiant trouvé avec CIN: {cin}.")
        return objet

    def get_all(self) -> list[Etudiant]:
        return self._dao.get_all()

    def update(self, etudiant: Etudiant) -> Etudiant:
        if not isinstance(etudiant, Etudiant):
            raise TypeError("L'objet fourni n'est pas une instance de Etudiant")

        self._dao.get_by_id(etudiant.cin)
    
        try:
            return self._dao.update(etudiant)
        except IntegrityError:
            raise ValueError(f"Conflit lors de la mise à jour de l'étudiant {etudiant.cin}.")
    
    def delete(self, cin: str) -> bool:
        self.get_by_id(cin)
        return self._dao.delete(cin)
    
    def get_niveau_by_id(self, niveau_id: int):
        return self._niveau_service.get_by_id(niveau_id)

    def get_filiere_by_id(self, filiere_id: int):
        return self._filiere_service.get_by_id(filiere_id)

    def get_groupeScolaire_by_id(self, groupe_id: int):
        return self._groupe_scolaire_service.get_by_id(groupe_id)
    
    def get_all_niveaux(self):
        return self._niveau_service.get_all()

    def get_all_filieres(self):
        return self._filiere_service.get_all()

    def get_all_groupe_scolaires(self):
        return self._groupe_scolaire_service.get_all()