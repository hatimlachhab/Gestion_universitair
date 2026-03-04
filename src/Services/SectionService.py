from DAOs.SectionDAO import SectionDAO
from Models.Section import Section
from Services.BaseService import BaseService
from mysql.connector import IntegrityError

class SectionService(BaseService):
    def __init__(self,section_dao: SectionDAO | None = None):
        self._dao = section_dao or SectionDAO()

    def add(self, section: Section) -> Section:
        if not isinstance(section, Section):
            raise TypeError("L'objet fourni n'est pas une instance de Section")
        try:
            return self._dao.add(section)
        except IntegrityError:
            raise ValueError(f"La section '{section.section}' existe déjà (contrainte d'unicité).")
    
    def add_interactive(self,section_nom: str) -> Section:
        if not isinstance(section_nom, str) or not section_nom.strip():
            raise ValueError("Nom invalide.")
        section = Section(id = None, section=section_nom.strip())
        
        return self.add(section)    

    
    def get_by_id(self, entity_id: int) -> Section:
        if not isinstance(entity_id,int) or entity_id <= 0:
            raise ValueError("L'ID doit être un entier positif.")
        objet = self._dao.get_by_id(entity_id)
        if objet is None:
            raise ValueError(f"Aucune section trouvée avec l'ID {entity_id}.")
        return objet

    def get_all(self) -> list[Section]:
        return self._dao.get_all()

    def update(self, section: Section) -> Section:
        if not isinstance(section, Section):
            raise TypeError("L'objet fourni n'est pas une instance de Section")
        if section.id is None:
            raise ValueError("Impossible de mettre à jour une section sans ID.")
        existing = self._dao.get_by_id(section.id)
        if existing is None:
            raise ValueError(f"Aucune section trouvée avec l'ID {section.id}.")
        try:
            return self._dao.update(section)
        except IntegrityError:
            raise ValueError(f"La section '{section.section}' existe déjà.")

    def delete(self, entity_id: int) -> bool:
        if self._dao.get_by_id(entity_id) is None:
            raise ValueError(f"Aucune section trouvée avec l'ID {entity_id}.")
        return self._dao.delete(entity_id)