from tabulate import tabulate
from Models.Departement import Departement
from Services.DepartementService import DepartementService
from UI.BaseUI import BaseUI

class DepartementUI(BaseUI):
    def __init__(self, departement_service: DepartementService | None = None):
        self._service = departement_service or DepartementService()
    
    def add(self,departement: Departement) -> None:
        try:
            self._service.add(departement)
            print("✅ Département ajouté avec succès.")
        except Exception as e:
            print(f"❌ Erreur: {e}")

    def add_interactive(self) -> None:
        departement_nom = input("Entrez le nom du département: ")
        try:
            departement = self._service.add_interactive(departement_nom)
            print(f"✅ Département '{departement.nom}' ajouté avec succès (ID: {departement.id}).")
        except Exception as e:
            print(f"❌ Erreur: {e}")     

    def get_by_id(self, entity_id: int) -> None:
        try:
            departement = self._service.get_by_id(entity_id)
            if not departement:
                print(f"⚠️ Aucun département trouvé avec (ID: {entity_id}).")
                return
            Headers = ["ID", "Département"]
            print(tabulate([[departement.id, departement.nom]], Headers, tablefmt="pretty"))
        except Exception as e:
            print(f"❌ Erreur: {e}")

    def get_all(self) -> None:
        try:
            departements = self._service.get_all()
            if not departements:
                print("⚠️ Aucun département trouvé.")
                return
            Headers = ["ID", "Département"]
            table = [[d.id, d.nom] for d in departements]
            print(tabulate(table, Headers, tablefmt="pretty"))
        except Exception as e:
            print(f"❌ Erreur: {e}")

    def update(self, departement: Departement) -> None:
        try:
            updated = self._service.update(departement)
            print(f"✅ Département mis à jour avec succès.")
            Headers = ["ID", "Département"]
            print(tabulate([[updated.id, updated.nom]], Headers, tablefmt="pretty"))
        except Exception as e:
            print(f"❌ Erreur: {e}")

    def delete(self, entity_id: int) -> None:
        try:
            if self._service.delete(entity_id):
                print(f"✅ Département avec ID {entity_id} supprimé avec succès.")
            else:
                print(f"⚠️ Aucun département trouvé avec ID {entity_id}.")
        except Exception as e:
            print(f"❌ Erreur: {e}")

    def menu(self):
        while True:
            print("\n📚 === MENU Département ===")
            print("1️⃣  ➕ Ajouter un département")
            print("2️⃣  📋 Afficher tous les départements")
            print("3️⃣  🔍 Rechercher par ID")
            print("4️⃣  ✏️  Modifier un département")
            print("5️⃣  🗑️  Supprimer un département")
            print("0️⃣  🔙 Retour")

            choix = input("🎯 Votre choix: ")

            if choix == "1":
                print("\n➕ Ajout d'un département")
                self.add_interactive()

            elif choix == "2":
                print("\n📋 Liste des départements")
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
                    self.update(Departement(id=id, nom=nom))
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
                  