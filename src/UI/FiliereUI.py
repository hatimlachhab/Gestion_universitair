from tabulate import tabulate
from Models.Filiere import Filiere
from Services.FiliereService import FiliereService
from UI.BaseUI import BaseUI

class FiliereUI(BaseUI):
    def __init__(self, filiere_service: FiliereService | None = None):
        self._service = filiere_service or FiliereService()
    
    def add(self,filiere: Filiere) -> None:
        try:
            self._service.add(filiere)
            print("✅ Filière ajoutée avec succès.")
        except Exception as e:
            print(f"❌ Erreur: {e}")

    def add_interactive(self) -> None:
        filiere_libelle = input("Entrez le libellé de la filière: ")
        try:
            filiere = self._service.add_interactive(filiere_libelle)
            print(f"✅ Filière '{filiere.libelle}' ajoutée avec succès (ID: {filiere.id}).")
        except Exception as e:
            print(f"❌ Erreur: {e}")     

    def get_by_id(self, entity_id: int) -> None:
        try:
            filiere = self._service.get_by_id(entity_id)
            if not filiere:
                print(f"⚠️ Aucune filière trouvée avec (ID: {entity_id}).")
                return
            Headers = ["ID", "Filière"]
            print(tabulate([[filiere.id, filiere.libelle]], Headers, tablefmt="pretty"))
        except Exception as e:
            print(f"❌ Erreur: {e}")

    def get_all(self) -> None:
        try:
            filieres = self._service.get_all()
            if not filieres:
                print("⚠️ Aucune filière trouvée.")
                return
            Headers = ["ID", "Filière"]
            table = [[f.id, f.libelle] for f in filieres]
            print(tabulate(table, Headers, tablefmt="pretty"))
        except Exception as e:
            print(f"❌ Erreur: {e}")

    def update(self, filiere: Filiere) -> None:
        try:
            updated = self._service.update(filiere)
            print(f"✅ Filière mise à jour avec succès.")
            Headers = ["ID", "Filière"]
            print(tabulate([[updated.id, updated.libelle]], Headers, tablefmt="pretty"))
        except Exception as e:
            print(f"❌ Erreur: {e}")

    def delete(self, entity_id: int) -> None:
        try:
            if self._service.delete(entity_id):
                print(f"✅ Filière avec ID {entity_id} supprimée avec succès.")
            else:
                print(f"⚠️ Aucune filière trouvée avec ID {entity_id}.")
        except Exception as e:
            print(f"❌ Erreur: {e}")

    def menu(self):
        while True:
            print("\n📚 === MENU Filière ===")
            print("1️⃣  ➕ Ajouter une filière")
            print("2️⃣  📋 Afficher toutes les filières")
            print("3️⃣  🔍 Rechercher par ID")
            print("4️⃣  ✏️  Modifier une filière")
            print("5️⃣  🗑️  Supprimer une filière")
            print("0️⃣  🔙 Retour")

            choix = input("🎯 Votre choix: ")

            if choix == "1":
                print("\n➕ Ajout d'une filière")
                self.add_interactive()

            elif choix == "2":
                print("\n📋 Liste des filières")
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
                    self.update(Filiere(id=id, niveau=nom))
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
              