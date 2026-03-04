from DAOs.SalleDAO import SalleDAO
from Services.DepartementService import DepartementService
from Services.SalleService import SalleService
from tabulate import tabulate

class SalleUI:
    def __init__(self, salle_service: SalleService | None = None):
                if salle_service is None:
                    salle_dao = SalleDAO()
                    departement_service = DepartementService()
                    
                    self._service = SalleService(
                        salle_dao, departement_service
                    )
                else:
                    self._service = salle_service

    def _afficher_departements(self):
        departements = self._service.get_all_departements()
        table = [[d.id, d.nom] for d in departements]
        print(tabulate(table, ["ID", "Département"], tablefmt="pretty"))

    def add_interactive(self) -> None:
        try:
            N_salle = int(input("🆔 N° Salle: ").strip())

            print("\n📘 Choisir une departement :")
            self._afficher_departements()
            departement_id = int(input("➡️ ID Département: "))

            salle = self._service.add_interactive(
                N_salle,departement_id
            )

            print(f"\n✅ Salle '{salle.N_salle}' ajoutée avec succès.")

        except Exception as e:
            print(f"\n❌ Erreur: {e}")    

    def get_by_id(self, id: int) -> None:
        try:
            salle = self._service.get_by_id(id)
            Headers = ["ID", "N° Salle", "Département"]
            table = [[
                salle.id,
                salle.N_salle,
                salle.departement.nom
            ]]
            print(tabulate(table, Headers, tablefmt="pretty"))
        except Exception as e:
            print(f"❌ Erreur: {e}")

    def get_all(self) -> None:
        try:
            salles = self._service.get_all()
            if not salles:
                print("⚠️ Aucune salle trouvée.")
                return
            Headers = ["ID", "N° Salle", "Département"]
            table = [
                [
                    s.id,
                    s.N_salle,
                    s.departement.nom
                ]
                for s in salles
            ]
            print(tabulate(table, Headers, tablefmt="pretty"))
        except Exception as e:
            print(f"❌ Erreur: {e}")

    def update_interactive(self) -> None:
        try:
            id = int(input("✏️ ID de la salle à modifier: ").strip())
            salle = self._service.get_by_id(id)

            print("\n📋 Données actuelles :")
            self.get_by_id(id)

            print("\n🛠️ Que voulez-vous modifier ?")
            print("1️⃣  N° Salle")
            print("2️⃣  Département")
            print("0️⃣  Terminer")

            while True:
                choix = input("🎯 Choix: ")

                if choix == "1":
                    salle.N_salle = int(input("📝 Nouveau N° Salle: ").strip())
                elif choix == "2":
                    print("\n📘 Liste des départements :")
                    self._afficher_departements()
                    departement_id = int(input("➡️ ID Département: "))
                    salle.departement = self._service.get_departement_by_id(departement_id)
                elif choix == "0":
                    break
                else:
                    print("⚠️ Choix invalide.")

            updated = self._service.update(salle)

            print("\n✅ Salle mise à jour avec succès.")
            self.get_by_id(updated.id)

        except Exception as e:
            print(f"\n❌ Erreur: {e}")

    def delete(self) -> None:
        try:
            id = int(input("🗑️ ID de la salle à supprimer: "))
            self._service.delete(id)
            print("✅ Salle supprimée avec succès.")

        except Exception as e:
            print(f"❌ Erreur: {e}")

    def menu(self):
        while True:
            print("\n📚 === MENU Salle ===")
            print("1️⃣  ➕ Ajouter une salle")
            print("2️⃣  📋 Afficher toutes les salles")
            print("3️⃣  🔍 Rechercher par ID")
            print("4️⃣  ✏️  Modifier une salle")
            print("5️⃣  🗑️  Supprimer une salle")
            print("0️⃣  🔙 Retour")

            choix = input("🎯 Votre choix: ")

            if choix == "1":
                print("\n➕ Ajout d'une salle")
                self.add_interactive()

            elif choix == "2":
                print("\n📋 Liste des salles")
                self.get_all()

            elif choix == "3":
                id = int(input("🔍 ID: "))
                self.get_by_id(id)

            elif choix == "4":
                self.update_interactive()

            elif choix == "5":
                self.delete()

            elif choix == "0":
                print("🔙 Retour au menu principal...")
                break

            else:
                print("⚠️ Choix invalide, veuillez réessayer.")       
                  