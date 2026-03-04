import traceback

from DAOs.PolycopeDAO import PolycopeDAO
from DAOs.ProfesseurDAO import ProfesseurDAO
from Services.DepartementService import DepartementService
from Services.FiliereService import FiliereService
from Services.NiveauService import NiveauService
from Services.PolycopeService import PolycopeService
from tabulate import tabulate

from Services.ProfesseurService import ProfesseurService
from Services.SpecialiteService import SpecialiteService

class PolycopeUI:
    def __init__(self, polycope_service: PolycopeService | None = None):

                polycope_dao = PolycopeDAO()
                professeur_dao = ProfesseurDAO()
                
                niveau_service = NiveauService()
                filiere_service = FiliereService()
                departement_service = DepartementService()
                specialite_service = SpecialiteService()
                
                professeur_service = ProfesseurService(
                    professeur_dao,
                    departement_service,
                    specialite_service
                )

                self._service = polycope_service or PolycopeService(
                    polycope_dao,
                    niveau_service,
                    filiere_service,
                    professeur_service
                )

    def _afficher_niveaux(self):
        niveaux = self._service.get_all_niveaux()
        table = [[n.id, n.niveau] for n in niveaux]
        print(tabulate(table, ["ID", "Niveau"], tablefmt="pretty"))

    def _afficher_filieres(self):
        filieres = self._service.get_all_filieres()
        table = [[f.id, f.libelle] for f in filieres]
        print(tabulate(table, ["ID", "Filière"], tablefmt="pretty"))

    def _afficher_professeurs(self):
        professeurs = self._service.get_all_professeurs()
        table = [[p.cin, p.nom, p.prenom] for p in professeurs]
        print(tabulate(table, ["CIN", "Nom", "Prénom"], tablefmt="pretty"))

    def add_interactive(self) -> None:
        try:
            titre = input("🆔 Titre: ").strip()
            fichier_pdf = input("👤 Fichier PDF: ").strip()
            
            print("\n🏫 Choisir un professeur scolaire :")
            self._afficher_professeurs()
            professeur_id = input("➡️ CIN Professeur: ")

            sommaire = input("👤 Sommaire: ").strip()

            print("\n📘 Choisir un niveau :")
            self._afficher_niveaux()
            niveau_id = int(input("➡️ ID Niveau: "))

            print("\n📚 Choisir une filière :")
            self._afficher_filieres()
            filiere_id = int(input("➡️ ID Filière: "))

            polycope = self._service.add_interactive(
                titre, fichier_pdf, professeur_id, 
                sommaire, niveau_id, filiere_id
            )

            print(f"\n✅ Polycope '{polycope.titre}' ajouté avec succès.")

        except Exception as e:
            traceback.print_exc()    

    def get_by_id(self, id: int) -> None:
        try:
            polycope = self._service.get_by_id(id)
            Headers = ["ID", "Titre", "Fichier PDF", "Professeur",
                       "Sommaire", "Niveau", "Filière"]

            table = [[
                polycope.id,
                polycope.titre,
                polycope.fichier_pdf,
                polycope.ecrivain.nom + " " + polycope.ecrivain.prenom,
                polycope.sommaire,
                polycope.niveau.niveau,
                polycope.filiere.libelle
            ]]
            print(tabulate(table, Headers, tablefmt="pretty"))
        except Exception as e:
            print(f"❌ Erreur: {e}")

    def get_all(self) -> None:
        try:
            polycopes = self._service.get_all()
            if not polycopes:
                print("⚠️ Aucun polycope trouvé.")
                return
            Headers = ["ID", "Titre", "Fichier PDF", "Professeur",
                    "Sommaire", "Niveau", "Filière"]
            table = [
                [
                    p.id,
                    p.titre,
                    p.fichier_pdf,
                    p.ecrivain.nom + " " + p.ecrivain.prenom,
                    p.sommaire,
                    p.niveau.niveau,
                    p.filiere.libelle
                ]
                for p in polycopes
            ]
            print(tabulate(table, Headers, tablefmt="pretty"))
        except Exception as e:
            print(f"❌ Erreur: {e}")

    def update_interactive(self) -> None:
        try:
            id = int(input("✏️ id de polycope à modifier: ").strip())
            polycope = self._service.get_by_id(id)

            print("\n📋 Données actuelles :")
            self.get_by_id(id)

            print("\n🛠️ Que voulez-vous modifier ?")
            print("1️⃣  Titre")
            print("2️⃣  Fichier PDF")
            print("3️⃣  Professeur")
            print("4️⃣  Sommaire")
            print("5️⃣  Niveau")
            print("6️⃣  Filière")
            print("0️⃣  Terminer")

            while True:
                choix = input("🎯 Choix: ")

                if choix == "1":
                    polycope.titre = input("📝 Nouveau titre: ").strip()

                elif choix == "2":
                    polycope.fichier_pdf = input("📝 Nouveau fichier PDF: ").strip()

                elif choix == "3":
                    print("\n🏫 Liste des professeurs :")
                    self._afficher_professeurs()
                    professeur_id = input("➡️ CIN Professeur: ")
                    polycope.ecrivain = self._service.get_professeur_by_id(professeur_id)

                elif choix == "4":
                    polycope.sommaire = input("📝 Nouveau sommaire: ").strip()

                elif choix == "5":
                    print("\n📘 Liste des niveaux :")
                    self._afficher_niveaux()
                    niveau_id = int(input("➡️ ID Niveau: "))
                    polycope.niveau = self._service.get_niveau_by_id(niveau_id)

                elif choix == "9":
                    print("\n📚 Liste des filières :")
                    self._afficher_filieres()
                    filiere_id = int(input("➡️ ID Filière: "))
                    polycope.filiere = self._service.get_filiere_by_id(filiere_id)

                elif choix == "0":
                    break

                else:
                    print("⚠️ Choix invalide.")

            updated = self._service.update(polycope)

            print("\n✅ Polycope mis à jour avec succès.")
            self.get_by_id(updated.id)

        except Exception as e:
            print(f"\n❌ Erreur: {e}")


    def delete(self) -> None:
        try:
            id = int(input("🗑️ id à supprimer: ").strip())
            self._service.delete(id)
            print("✅ Polycope supprimé avec succès.")

        except Exception as e:
            print(f"❌ Erreur: {e}")

    def menu(self):
        while True:
            print("\n📚 === MENU Polycope ===")
            print("1️⃣  ➕ Ajouter un polycope")
            print("2️⃣  📋 Afficher tous les polycoopes")
            print("3️⃣  🔍 Rechercher par ID")
            print("4️⃣  ✏️  Modifier un polycope")
            print("5️⃣  🗑️  Supprimer un polycope")
            print("0️⃣  🔙 Retour")

            choix = input("🎯 Votre choix: ")

            if choix == "1":
                print("\n➕ Ajout d'un polycope")
                self.add_interactive()

            elif choix == "2":
                print("\n📋 Liste des polycoopes")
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
                  