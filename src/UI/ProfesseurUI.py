from DAOs.ProfesseurDAO import ProfesseurDAO
from Services.DepartementService import DepartementService
from Services.ProfesseurService import ProfesseurService
from tabulate import tabulate

from Services.SpecialiteService import SpecialiteService

class ProfesseurUI:
    def __init__(self, professeur_service: ProfesseurService | None = None):
                if professeur_service is None:
                    professeur_dao = ProfesseurDAO()
                    departement_service = DepartementService()
                    specialite_service = SpecialiteService()

                    self._service = ProfesseurService(
                        professeur_dao,
                        departement_service,
                        specialite_service
                    )
                else:
                    self._service = professeur_service

    def _afficher_departements(self):
        departements = self._service.get_all_departements()
        table = [[d.id, d.nom] for d in departements]
        print(tabulate(table, ["ID", "Département"], tablefmt="pretty"))

    def _afficher_specialites(self):
        specialites = self._service.get_all_specialites()
        table = [[s.id, s.specialite] for s in specialites]
        print(tabulate(table, ["ID", "Spécialité"], tablefmt="pretty"))

    def add_interactive(self) -> None:
        try:
            cin = input("🆔 CIN: ").strip()
            prenom = input("👤 Prénom: ").strip()
            nom = input("👤 Nom: ").strip()
            date_naissance = input("📅 Date de naissance (YYYY-MM-DD): ").strip()
            email = input("📧 Email: ").strip()
            telephone = input("📞 Téléphone: ").strip()
            adresse = input("🏠 Adresse: ").strip()

            print("\n📘 Choisir une departement :")
            self._afficher_departements()
            departement_id = int(input("➡️ ID Département: "))

            print("\n📚 Choisir une specialite :")
            self._afficher_specialites()
            specialite_id = int(input("➡️ ID Spécialité: "))

            date_embauche = input("📅 Date d'embauche (YYYY-MM-DD): ").strip()

            professeur = self._service.add_interactive(
                cin, prenom, nom, date_naissance,
                email, telephone, adresse,
                departement_id, specialite_id, date_embauche
            )

            print(f"\n✅ Professeur '{professeur.nom} {professeur.prenom}' ajouté avec succès.")

        except Exception as e:
            print(f"\n❌ Erreur: {e}")    

    def get_by_id(self, cin: str) -> None:
        try:
            professeur = self._service.get_by_id(cin)
            Headers = ["CIN", "Prénom", "Nom", "Date de naissance",
                      "Email", "Téléphone", "Adresse", "Département",
                      "Spécialité", "Date d'embauche"]
            table = [[
                professeur.cin,
                professeur.prenom,
                professeur.nom,
                professeur.date_naissance,
                professeur.email,
                professeur.telephone,
                professeur.adresse,
                professeur.departement.id,
                professeur.specialite.id,
                professeur.date_embauche
            ]]
            print(tabulate(table, Headers, tablefmt="pretty"))
        except Exception as e:
            print(f"❌ Erreur: {e}")

    def get_all(self) -> None:
        try:
            professeurs = self._service.get_all()
            if not professeurs:
                print("⚠️ Aucun professeur trouvé.")
                return
            Headers = ["CIN", "Prénom", "Nom", "Date de naissance",
                    "Email", "Téléphone", "Adresse", "Département",
                    "Spécialité", "Date d'embauche"]
            table = [
                [
                    p.cin,
                    p.prenom,
                    p.nom,
                    p.date_naissance,
                    p.email,
                    p.telephone,
                    p.adresse,
                    p.departement.id,
                    p.specialite.id,
                    p.date_embauche
                ]
                for p in professeurs
            ]
            print(tabulate(table, Headers, tablefmt="pretty"))
        except Exception as e:
            print(f"❌ Erreur: {e}")

    def update_interactive(self) -> None:
        try:
            cin = input("✏️ CIN du professeur à modifier: ").strip()
            professeur = self._service.get_by_id(cin)

            print("\n📋 Données actuelles :")
            self.get_by_id(cin)

            print("\n🛠️ Que voulez-vous modifier ?")
            print("1️⃣  Prénom")
            print("2️⃣  Nom")
            print("3️⃣  Date de naissance")
            print("4️⃣  Email")
            print("5️⃣  Téléphone")
            print("6️⃣  Adresse")
            print("7️⃣  Departement")
            print("8️⃣  Specialite")
            print("9️⃣  Date d'embauche")
            print("0️⃣  Terminer")

            while True:
                choix = input("🎯 Choix: ")

                if choix == "1":
                    professeur.prenom = input("📝 Nouveau prénom: ").strip()

                elif choix == "2":
                    professeur.nom = input("📝 Nouveau nom: ").strip()

                elif choix == "3":
                    professeur.date_naissance = input("📝 Nouvelle date (YYYY-MM-DD): ").strip()

                elif choix == "4":
                    professeur.email = input("📝 Nouvel email: ").strip()

                elif choix == "5":
                    professeur.telephone = input("📝 Nouveau téléphone: ").strip()

                elif choix == "6":
                    professeur.adresse = input("📝 Nouvelle adresse: ").strip()

                elif choix == "7":
                    print("\n📘 Liste des départements :")
                    self._afficher_departements()
                    departement_id = int(input("➡️ ID Département: "))
                    professeur.departement = self._service.get_departement_by_id(departement_id)

                elif choix == "8":
                    print("\n📚 Liste des spécialités :")
                    self._afficher_specialites()
                    specialite_id = int(input("➡️ ID Spécialité: "))
                    professeur.specialite = self._service.get_specialite_by_id(specialite_id)

                elif choix == "9":
                    professeur.date_embauche = input("📝 Nouvelle date d'embauche (YYYY-MM-DD): ").strip()

                elif choix == "0":
                    break

                else:
                    print("⚠️ Choix invalide.")

            updated = self._service.update(professeur)

            print("\n✅ Professeur mis à jour avec succès.")
            self.get_by_id(updated.cin)

        except Exception as e:
            print(f"\n❌ Erreur: {e}")

    def delete(self) -> None:
        try:
            cin = input("🗑️ CIN à supprimer: ")
            self._service.delete(cin)
            print("✅ Professeur supprimé avec succès.")

        except Exception as e:
            print(f"❌ Erreur: {e}")

    def menu(self):
        while True:
            print("\n📚 === MENU Professeur ===")
            print("1️⃣  ➕ Ajouter un professeur")
            print("2️⃣  📋 Afficher tous les professeurs")
            print("3️⃣  🔍 Rechercher par CIN")
            print("4️⃣  ✏️  Modifier un professeur")
            print("5️⃣  🗑️  Supprimer un professeur")
            print("0️⃣  🔙 Retour")

            choix = input("🎯 Votre choix: ")

            if choix == "1":
                print("\n➕ Ajout d'un professeur")
                self.add_interactive()

            elif choix == "2":
                print("\n📋 Liste des professeurs")
                self.get_all()

            elif choix == "3":
                Cin = str(input("🔍 CIN: "))
                self.get_by_id(Cin)

            elif choix == "4":
                self.update_interactive()

            elif choix == "5":
                self.delete()

            elif choix == "0":
                print("🔙 Retour au menu principal...")
                break

            else:
                print("⚠️ Choix invalide, veuillez réessayer.")       
                  