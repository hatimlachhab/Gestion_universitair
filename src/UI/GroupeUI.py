from tabulate import tabulate
from Models.Groupe import Groupe
from Services.GroupeService import GroupeService
from UI.BaseUI import BaseUI

class GroupeUI(BaseUI):
    def __init__(self, groupe_service: GroupeService | None = None):
        self._service = groupe_service or GroupeService()
    
    def add(self,groupe: Groupe) -> None:
        try:
            self._service.add(groupe)
            print("✅ Groupe ajouté avec succès.")
        except Exception as e:
            print(f"❌ Erreur: {e}")

    def add_interactive(self) -> None:
        groupe_nom = input("Entrez le nom du groupe: ")
        try:
            groupe = self._service.add_interactive(groupe_nom)
            print(f"✅ Groupe '{groupe.groupe}' ajouté avec succès (ID: {groupe.id}).")
        except Exception as e:
            print(f"❌ Erreur: {e}")     

    def get_by_id(self, entity_id: int) -> None:
        try:
            groupe = self._service.get_by_id(entity_id)
            if not groupe:
                print(f"⚠️ Aucun groupe trouvé avec (ID: {entity_id}).")
                return
            Headers = ["ID", "Groupe"]
            print(tabulate([[groupe.id, groupe.groupe]], Headers, tablefmt="pretty"))
        except Exception as e:
            print(f"❌ Erreur: {e}")

    def get_all(self) -> None:
        try:
            groupes = self._service.get_all()
            if not groupes:
                print("⚠️ Aucun groupe trouvé.")
                return
            Headers = ["ID", "Groupe"]
            table = [[g.id, g.groupe] for g in groupes]
            print(tabulate(table, Headers, tablefmt="pretty"))
        except Exception as e:
            print(f"❌ Erreur: {e}")

    def update(self, groupe: Groupe) -> None:
        try:
            updated = self._service.update(groupe)
            print(f"✅ Groupe mis à jour avec succès.")
            Headers = ["ID", "Groupe"]
            print(tabulate([[updated.id, updated.groupe]], Headers, tablefmt="pretty"))
        except Exception as e:
            print(f"❌ Erreur: {e}")

    def delete(self, entity_id: int) -> None:
        try:
            self._service.delete(entity_id)
            print(f"✅ Groupe avec ID {entity_id} supprimé avec succès.")

        except Exception as e:
            print(f"❌ Erreur: {e}")

    def menu(self):
        while True:
            print("\n📚 === MENU Groupe ===")
            print("1️⃣  ➕ Ajouter un groupe")
            print("2️⃣  📋 Afficher tous les groupes")
            print("3️⃣  🔍 Rechercher par ID")
            print("4️⃣  ✏️  Modifier un groupe")
            print("5️⃣  🗑️  Supprimer un groupe")
            print("0️⃣  🔙 Retour")

            choix = input("🎯 Votre choix: ")

            if choix == "1":
                print("\n➕ Ajout d'un groupe")
                self.add_interactive()

            elif choix == "2":
                print("\n📋 Liste des groupes")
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
                    self.update(Groupe(id=id, groupe=nom))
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
          