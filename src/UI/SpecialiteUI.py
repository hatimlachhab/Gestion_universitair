from tabulate import tabulate
from Models.Specialite import Specialite
from Services.SpecialiteService import SpecialiteService
from UI.BaseUI import BaseUI

class SpecialiteUI(BaseUI):
    def __init__(self, specialite_service: SpecialiteService | None = None):
        self._service = specialite_service or SpecialiteService()
    
    def add(self,specialite: Specialite) -> None:
        try:
            self._service.add(specialite)
            print("✅ Spécialité ajoutée avec succès.")
        except Exception as e:
            print(f"❌ Erreur: {e}")

    def add_interactive(self) -> None:
        specialite_nom = input("Entrez le nom de la spécialité: ")
        try:
            specialite = self._service.add_interactive(specialite_nom)
            print(f"✅ Spécialité '{specialite.specialite}' ajoutée avec succès (ID: {specialite.id}).")
        except Exception as e:
            print(f"❌ Erreur: {e}")     

    def get_by_id(self, entity_id: int) -> None:
        try:
            specialite = self._service.get_by_id(entity_id)
            if not specialite:
                print(f"⚠️ Aucune spécialité trouvée avec (ID: {entity_id}).")
                return
            Headers = ["ID", "Spécialité"]
            print(tabulate([[specialite.id, specialite.specialite]], Headers, tablefmt="pretty"))
        except Exception as e:
            print(f"❌Erreur: {e}")

    def get_all(self) -> None:
        try:
            specialites = self._service.get_all()
            if not specialites:
                print("⚠️ Aucune spécialité trouvée.")
                return
            Headers = ["ID", "Spécialité"]
            table = [[s.id, s.specialite] for s in specialites]
            print(tabulate(table, Headers, tablefmt="pretty"))
        except Exception as e:
            print(f"❌ Erreur: {e}")

    def update(self, specialite: Specialite) -> None:
        try:
            updated = self._service.update(specialite)
            print(f"✅ Spécialité mise à jour avec succès.")
            Headers = ["ID", "Spécialité"]
            print(tabulate([[updated.id, updated.specialite]], Headers, tablefmt="pretty"))
        except Exception as e:
            print(f"❌ Erreur: {e}")

    def delete(self, entity_id: int) -> None:
        try:
            if self._service.delete(entity_id):
                print(f"✅ Spécialité avec ID {entity_id} supprimée avec succès.")
            else:
                print(f"⚠️ Aucune spécialité trouvée avec ID {entity_id}.")
        except Exception as e:
            print(f"❌Erreur: {e}")

    def menu(self):
        while True:
            print("\n📚 === MENU SPÉCIALITÉ ===")
            print("1️⃣  ➕ Ajouter une spécialité")
            print("2️⃣  📋 Afficher toutes les spécialités")
            print("3️⃣  🔍 Rechercher par ID")
            print("4️⃣  ✏️  Modifier une spécialité")
            print("5️⃣  🗑️  Supprimer une spécialité")
            print("0️⃣  🔙 Retour")

            choix = input("🎯 Votre choix: ")

            if choix == "1":
                print("\n➕ Ajout d'une spécialité")
                self.add_interactive()

            elif choix == "2":
                print("\n📋 Liste des spécialités")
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
                    self.update(Specialite(id=id, specialite=nom))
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
          