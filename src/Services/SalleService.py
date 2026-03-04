from DAOs.SalleDAO import SalleDAO
from Models.Salle import Salle
from Services.BaseService import BaseService
from mysql.connector import IntegrityError

from Services.DepartementService import DepartementService
from Services.SpecialiteService import SpecialiteService

class SalleService(BaseService):
    def __init__(self,salle_dao: SalleDAO,
                 departement_service: DepartementService,
                ):
        self._dao = salle_dao
        self._departement_service = departement_service 

    def add(self, salle: Salle) -> Salle:
        if not isinstance(salle, Salle):
            raise TypeError("L'objet fourni n'est pas une instance de Salle")
        try:
            return self._dao.add(salle)
        except IntegrityError:
            raise ValueError(f"La salle (N°: {salle.N_salle}) existe déjà (contrainte d'unicité).")
    
    def add_interactive(self, N_salle: int, departement_id: int) -> Salle:
        
        departement = self._departement_service.get_by_id(departement_id)
        
        salle = Salle(
        N_salle=N_salle,
        departement=departement
    )
        
        return self.add(salle)    
    
    def get_by_id(self, id: int) -> Salle:
        if not isinstance(id,int) or id <= 0:
            raise ValueError("L'ID de la salle doit être un entier non nul.")
        objet = self._dao.get_by_id(id)
        if objet is None:
            raise ValueError(f"Aucune salle trouvée avec ID: {id}.")
        return objet

    def get_all(self) -> list[Salle]:
        return self._dao.get_all()

    def update(self, salle: Salle) -> Salle:
        if not isinstance(salle, Salle):
            raise TypeError("L'objet fourni n'est pas une instance de Salle")

        self._dao.get_by_id(salle.id)
        
        try:
            return self._dao.update(salle)
        except IntegrityError:
            raise ValueError(f"Conflit lors de la mise à jour de la salle {salle.id}.")
    
    def delete(self, id: int) -> bool:
        self.get_by_id(id)
        return self._dao.delete(id)
    
    def get_departement_by_id(self, departement_id: int):
        return self._departement_service.get_by_id(departement_id)
    
    def get_all_departements(self):
        return self._departement_service.get_all()
