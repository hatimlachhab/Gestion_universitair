from tabulate import tabulate
from Models.Niveau import Niveau
from Services.NiveauService import NiveauService
from UI.BaseUI import BaseUI

class NiveauUI(BaseUI):
    def __init__(self, niveau_service: NiveauService | None = None):
        self._service = niveau_service or NiveauService()
    
    def add(self,niveau: Niveau) -> None:
        try:
            self._service.add(niveau)
            print("✅ Niveau ajouté avec succès.")
        except Exception as e:
            print(f"❌ Erreur: {e}")

    def add_interactive(self) -> None:
        niveau_nom = input("Entrez le nom du niveau: ")
        try:
            niveau = self._service.add_interactive(niveau_nom)
            print(f"✅ Niveau '{niveau.niveau}' ajouté avec succès (ID: {niveau.id}).")
        except Exception as e:
            print(f"❌ Erreur: {e}")     

    def get_by_id(self, entity_id: int) -> None:
        try:
            niveau = self._service.get_by_id(entity_id)
            if not niveau:
                print(f"⚠️ Aucun niveau trouvé avec (ID: {entity_id}).")
                return
            Headers = ["ID", "Niveau"]
            print(tabulate([[niveau.id, niveau.niveau]], Headers, tablefmt="pretty"))
        except Exception as e:
            print(f"❌ Erreur: {e}")

    def get_all(self) -> None:
        try:
            niveaux = self._service.get_all()
            if not niveaux:
                print("⚠️ Aucun niveau trouvé.")
                return
            Headers = ["ID", "Niveau"]
            table = [[n.id, n.niveau] for n in niveaux]
            print(tabulate(table, Headers, tablefmt="pretty"))
        except Exception as e:
            print(f"❌ Erreur: {e}")

    def update(self, niveau: Niveau) -> None:
        try:
            updated = self._service.update(niveau)
            print(f"✅ Niveau mis à jour avec succès.")
            Headers = ["ID", "Niveau"]
            print(tabulate([[updated.id, updated.niveau]], Headers, tablefmt="pretty"))
        except Exception as e:
            print(f"❌ Erreur: {e}")

    def delete(self, entity_id: int) -> None:
        try:
            if self._service.delete(entity_id):
                print(f"✅ Niveau avec ID {entity_id} supprimée avec succès.")
            else:
                print(f"⚠️ Aucun niveau trouvée avec ID {entity_id}.")
        except Exception as e:
            print(f"❌ Erreur: {e}")

    def menu(self):
        while True:
            print("\n📚 === MENU Niveau ===")
            print("1️⃣  ➕ Ajouter un niveau")
            print("2️⃣  📋 Afficher toutes les niveaux")
            print("3️⃣  🔍 Rechercher par ID")
            print("4️⃣  ✏️  Modifier un niveau")
            print("5️⃣  🗑️  Supprimer un niveau")
            print("0️⃣  🔙 Retour")

            choix = input("🎯 Votre choix: ")

            if choix == "1":
                print("\n➕ Ajout d'un niveau")
                self.add_interactive()

            elif choix == "2":
                print("\n📋 Liste des niveaux")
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
                    self.update(Niveau(id=id, niveau=nom))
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
          