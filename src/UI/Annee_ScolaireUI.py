from Services.Annee_scolaireService import Annee_scolaireService
from UI.BaseUI import BaseUI
from tabulate import tabulate
from Models.Annee_Scolaire import Annee_Scolaire

class Annee_ScolaireUI(BaseUI):
    def __init__(self, anneeScolaire_service: Annee_scolaireService | None = None):
        self._service = anneeScolaire_service or Annee_scolaireService()
    
    def add(self, annee_scolaire) -> None:
        try:
            self._service.add(annee_scolaire)
            print("✅ Année scolaire ajoutée avec succès.")
        except Exception as e:
            print(f"❌ Erreur: {e}")

    def add_interactive(self) -> None:
        annee_scolaire_nom = input("Entrez le nom de l'année scolaire: ")
        try:
            annee_scolaire = self._service.add_interactive(annee_scolaire_nom)
            print(f"✅ Année scolaire '{annee_scolaire.annee_scolaire}' ajoutée avec succès (ID: {annee_scolaire.id}).")
        except Exception as e:
            print(f"❌ Erreur: {e}")     

    def get_by_id(self, entity_id: int) -> None:
        try:
            annee_scolaire = self._service.get_by_id(entity_id)
            if not annee_scolaire:
                print(f"⚠️ Aucune année scolaire trouvée avec (ID: {entity_id}).")
                return
            Headers = ["ID", "Année scolaire"]
            print(tabulate([[annee_scolaire.id, annee_scolaire.annee_scolaire]], Headers, tablefmt="pretty"))
        except Exception as e:
            print(f"❌Erreur: {e}")

    def get_all(self) -> None:
        try:
            annee_scolaires = self._service.get_all()
            if not annee_scolaires:
                print("⚠️ Aucune année scolaire trouvée.")
                return
            Headers = ["ID", "Année scolaire"]
            table = [[s.id, s.annee_scolaire] for s in annee_scolaires]
            print(tabulate(table, Headers, tablefmt="pretty"))
        except Exception as e:
            print(f"❌ Erreur: {e}")

    def update(self, annee_scolaire) -> None:
        try:
            updated = self._service.update(annee_scolaire)
            print(f"✅ Année scolaire mise à jour avec succès.")
            Headers = ["ID", "Année scolaire"]
            print(tabulate([[updated.id, updated.annee_scolaire]], Headers, tablefmt="pretty"))
        except Exception as e:
            print(f"❌ Erreur: {e}")

    def delete(self, entity_id: int) -> None:
        try:
            if self._service.delete(entity_id):
                print(f"✅ Année scolaire avec ID {entity_id} supprimée avec succès.")
            else:
                print(f"⚠️ Aucune année scolaire trouvée avec ID {entity_id}.")
        except Exception as e:
            print(f"❌Erreur: {e}")

    def menu(self):
        while True:
            print("\n📚 === MENU ANNÉE SCOLAIRE ===")
            print("1️⃣  ➕ Ajouter une année scolaire")
            print("2️⃣  📋 Afficher toutes les années scolaires")
            print("3️⃣  🔍 Rechercher par ID")
            print("4️⃣  ✏️  Modifier une année scolaire")
            print("5️⃣  🗑️  Supprimer une année scolaire")
            print("0️⃣  🔙 Retour")

            choix = input("🎯 Votre choix: ")

            if choix == "1":
                print("\n➕ Ajout d'une année scolaire")
                self.add_interactive()

            elif choix == "2":
                print("\n📋 Liste des années scolaires")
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
                    nom = input("📝 Nouveau annee scolaire: ")
                    self.update(Annee_Scolaire(id=id, annee_scolaire=nom))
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
          