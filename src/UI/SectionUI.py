from tabulate import tabulate
from Models.Section import Section
from Services.SectionService import SectionService
from UI.BaseUI import BaseUI

class SectionUI(BaseUI):
    def __init__(self, section_service: SectionService | None = None):
        self._service = section_service or SectionService()
    
    def add(self,section: Section) -> None:
        try:
            self._service.add(section)
            print("✅ Section ajoutée avec succès.")
        except Exception as e:
            print(f"❌ Erreur: {e}")

    def add_interactive(self) -> None:
        section_nom = input("Entrez le nom de la section: ")
        try:
            section = self._service.add_interactive(section_nom)
            print(f"✅ Section '{section.section}' ajoutée avec succès (ID: {section.id}).")
        except Exception as e:
            print(f"❌ Erreur: {e}")     

    def get_by_id(self, entity_id: int) -> None:
        try:
            section = self._service.get_by_id(entity_id)
            if not section:
                print(f"⚠️ Aucune section trouvée avec (ID: {entity_id}).")
                return
            Headers = ["ID", "Section"]
            print(tabulate([[section.id, section.section]], Headers, tablefmt="pretty"))
        except Exception as e:
            print(f"❌ Erreur: {e}")

    def get_all(self) -> None:
        try:
            section = self._service.get_all()
            if not section:
                print("⚠️ Aucune section trouvée.")
                return
            Headers = ["ID", "Section"]
            table = [[s.id, s.section] for s in section]
            print(tabulate(table, Headers, tablefmt="pretty"))
        except Exception as e:
            print(f"❌ Erreur: {e}")

    def update(self, section: Section) -> None:
        try:
            updated = self._service.update(section)
            print(f"✅ Section mise à jour avec succès.")
            Headers = ["ID", "Section"]
            print(tabulate([[updated.id, updated.section]], Headers, tablefmt="pretty"))
        except Exception as e:
            print(f"❌ Erreur: {e}")

    def delete(self, entity_id: int) -> None:
        try:
            if self._service.delete(entity_id):
                print(f"✅ Section avec ID {entity_id} supprimée avec succès.")
            else:
                print(f"⚠️ Aucune section trouvée avec ID {entity_id}.")
        except Exception as e:
            print(f"❌ Erreur: {e}")

    def menu(self):
        while True:
            print("\n📚 === MENU SECTION ===")
            print("1️⃣  ➕ Ajouter une section")
            print("2️⃣  📋 Afficher toutes les sections")
            print("3️⃣  🔍 Rechercher par ID")
            print("4️⃣  ✏️  Modifier une section")
            print("5️⃣  🗑️  Supprimer une section")
            print("0️⃣  🔙 Retour")

            choix = input("🎯 Votre choix: ")

            if choix == "1":
                print("\n➕ Ajout d'une section")
                self.add_interactive()

            elif choix == "2":
                print("\n📋 Liste des sections")
                self.get_all()

            elif choix == "3":
                try:
                    id = int(input("🔍 Entrez l'ID: "))
                    self.get_by_id(id)
                except ValueError:
                    print("❌ ID invalide.")

            elif choix == "4":
                try:
                    id = int(input("✏️  ID à modifier: "))
                    nom = input("📝 Nouveau nom: ")
                    self.update(Section(id=id, section=nom))
                except ValueError:
                    print("❌ ID invalide.")

            elif choix == "5":
                try:
                    id = int(input("🗑️ ID à supprimer: "))
                    self.delete(id)
                except ValueError:
                    print("❌ ID invalide.")

            elif choix == "0":
                print("🔙 Retour au menu principal...")
                break

            else:
                print("⚠️ Choix invalide, veuillez réessayer.")       
          