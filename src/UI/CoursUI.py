from DAOs.CoursDAO import CoursDAO
from DAOs.GroupeScolaireDAO import GroupeScolaireDAO
from DAOs.PolycopeDAO import PolycopeDAO
from DAOs.ProfesseurDAO import ProfesseurDAO
from DAOs.SalleDAO import SalleDAO
from Services.CoursService import CoursService
from tabulate import tabulate

from Services.DepartementService import DepartementService
from Services.FiliereService import FiliereService
from Services.GroupeService import GroupeService
from Services.Groupe_ScolaireService import Groupe_ScolaireService
from Services.NiveauService import NiveauService
from Services.Annee_scolaireService import Annee_scolaireService
from Services.PolycopeService import PolycopeService
from Services.ProfesseurService import ProfesseurService
from Services.SalleService import SalleService
from Services.SectionService import SectionService
from Services.SpecialiteService import SpecialiteService

class CoursUI:
    def __init__(self, cours_service: CoursService | None = None):
                
                cours_dao = CoursDAO()
                groupeScolaire_dao = GroupeScolaireDAO()
                professeur_dao = ProfesseurDAO()
                polycope_dao = PolycopeDAO()
                salle_dao = SalleDAO()
                
                niveau_service = NiveauService()
                filiere_service = FiliereService()
                section_service = SectionService()
                groupe_service = GroupeService()
                annee_scolaire_service = Annee_scolaireService()
                groupe_scolaire_service = Groupe_ScolaireService(
                    groupeScolaire_dao,
                    niveau_service,
                    filiere_service,
                    section_service,
                    groupe_service,
                    annee_scolaire_service
                )
                
                departement_service = DepartementService()
                specialite_service = SpecialiteService()
                professeur_service = ProfesseurService(
                    professeur_dao,
                    departement_service,
                    specialite_service
                )

                polycope_service = PolycopeService(
                    polycope_dao,
                    niveau_service,
                    filiere_service,
                    professeur_service                
                )

                salle_service = SalleService(
                    salle_dao,
                    departement_service
                )

                self._service = cours_service or CoursService(
                    cours_dao,
                    groupe_scolaire_service,
                    professeur_service,
                    polycope_service,
                    salle_service
                )

    def _afficher_polycopes(self):
        polycopes = self._service.get_all_polycopes()
        table = [[p.id, p.titre] for p in polycopes]
        print(tabulate(table, ["ID", "Titre"], tablefmt="pretty"))

    def _afficher_salles(self):
        salles = self._service.get_all_salles()
        table = [[s.id, s.N_salle] for s in salles]
        print(tabulate(table, ["ID", "Num de Salle"], tablefmt="pretty"))

    def _afficher_groupe_scolaires(self):
        groupe_scolaires = self._service.get_all_groupe_scolaires()
        table = [[g.id, g.niveau.niveau, g.section.section, g.groupe.groupe, g.annee_scolaire.annee_scolaire] for g in groupe_scolaires]
        print(tabulate(table, ["ID", "Niveau", "Section", "Groupe", "Année Scolaire"], tablefmt="pretty"))

    def _afficher_professeurs(self):
        professeurs = self._service.get_all_professeurs()
        table = [[p.cin, p.nom, p.prenom] for p in professeurs]
        print(tabulate(table, ["CIN", "Nom", "Prénom"], tablefmt="pretty"))

    def add_interactive(self) -> None:
        try:
            maitiere = input("📋 Matiere: ").strip()
            date_cours = input("📅 Date du cours (YYYY-MM-DD): ").strip()
            duree = input("⏱️ Durée (HH:MM): ").strip()

            print("\n📋 Choisir un groupe scolaire :")
            self._afficher_groupe_scolaires()
            groupe_scolaire_id = int(input("➡️ ID Groupe Scolaire: "))

            print("\n🏫 Choisir un professeur scolaire :")
            self._afficher_professeurs()
            professeur_id = input("➡️ Cin Professeur: ")

            print("\n📘 Choisir un polycope :")
            self._afficher_polycopes()
            polycope_id = int(input("➡️ ID Polycope: "))

            print("\n🏢 Choisir une salle :")
            self._afficher_salles()
            salle_id = int(input("➡️ ID Salle: "))

            cours = self._service.add_interactive(
                maitiere, date_cours, duree, groupe_scolaire_id,
                professeur_id, polycope_id, salle_id
            )

            print(f"\n✅ Cours id: '{cours.id}' ajouté avec succès.")

        except Exception as e:
            print(f"\n❌ Erreur: {e}")    

    def get_by_id(self, id: int) -> None:
        try:
            cours = self._service.get_by_id(id)
            Headers = ["ID", "Matière", "Date du Cours", "Durée", "Groupe Scolaire",
                       "Professeur", "Polycope", "Salle"]

            table = [[
                cours.id,
                cours.matiere,
                cours.date_cours,
                cours.duree,
                cours.groupe_scolaire.niveau.niveau + " section:" + cours.groupe_scolaire.section.section + " groupe:" + cours.groupe_scolaire.groupe.groupe,
                cours.professeur.nom + " " + cours.professeur.prenom,
                cours.polycope.titre,
                cours.salle.N_salle
            ]]
            print(tabulate(table, Headers, tablefmt="pretty"))
        except Exception as e:
            print(f"❌ Erreur: {e}")

    def get_all(self) -> None:
        try:
            cours = self._service.get_all()
            if not cours:
                print("⚠️ Aucun cours trouvé.")
                return
            Headers = ["ID", "Matière", "Date du Cours", "Durée", "Groupe Scolaire",
                    "Professeur", "Polycope", "Salle"]
            table = [
                [
                    c.id,
                    c.matiere,
                    c.date_cours,
                    c.duree,
                    c.groupe_scolaire.niveau.niveau + " section:" + c.groupe_scolaire.section.section + " groupe:" + c.groupe_scolaire.groupe.groupe,
                    c.professeur.nom + " " + c.professeur.prenom,
                    c.polycope.titre,
                    c.salle.N_salle
                ]
                for c in cours
            ]
            print(tabulate(table, Headers, tablefmt="pretty"))
        except Exception as e:
            print(f"❌ Erreur: {e}")

    def update_interactive(self) -> None:
        try:
            id = int(input("✏️ id de cours à modifier: ").strip())
            cours = self._service.get_by_id(id)

            print("\n📋 Données actuelles :")
            self.get_by_id(id)

            print("\n🛠️ Que voulez-vous modifier ?")
            print("1️⃣  Matière")
            print("2️⃣  Date du cours")
            print("3️⃣  Durée")
            print("4️⃣  Groupe scolaire")
            print("5️⃣  Professeur")
            print("6️⃣  Polycope")
            print("7️⃣  Salle")
            print("0️⃣  Terminer")

            while True:
                choix = input("🎯 Choix: ")

                if choix == "1":
                    cours.matiere = input("📝 Nouvelle matière: ").strip()

                elif choix == "2":
                    cours.date_cours = input("📝 Nouvelle date du cours (AAAA-MM-JJ): ").strip()
                
                elif choix == "3":
                    cours.duree = input("📝 Nouvelle durée (HH:MM): ").strip()

                elif choix == "4":
                    print("\n🏫 Liste des groupes scolaires :")
                    self._afficher_groupe_scolaires()
                    groupe_scolaire_id = int(input("➡️ ID Groupe Scolaire: "))
                    cours.groupe_scolaire = self._service.get_groupeScolaire_by_id(groupe_scolaire_id)
                
                elif choix == "5":
                    print("\n🏫 Liste des professeurs :")
                    self._afficher_professeurs()
                    professeur_id = input("➡️ CIN Professeur: ")
                    cours.professeur = self._service.get_professeur_by_id(professeur_id)


                elif choix == "6":
                    print("\n📘 Liste des polycoopes :")
                    self._afficher_polycopes()
                    polycope_id = int(input("➡️ ID Polycope: "))
                    cours.polycope = self._service.get_polycope_by_id(polycope_id)

                elif choix == "7":
                    print("\n🏢 Liste des salles :")
                    self._afficher_salles()
                    salle_id = int(input("➡️ ID Salle: "))
                    cours.salle = self._service.get_salle_by_id(salle_id)

                elif choix == "0":
                    break

                else:
                    print("⚠️ Choix invalide.")

            updated = self._service.update(cours)

            print("\n✅ Cours mis à jour avec succès.")
            self.get_by_id(updated.id)

        except Exception as e:
            print(f"\n❌ Erreur: {e}")


    def delete(self) -> None:
        try:
            id = int(input("🗑️ id à supprimer: ").strip())
            self._service.delete(id)
            print("✅ Cours supprimé avec succès.")

        except Exception as e:
            print(f"❌ Erreur: {e}")

    def menu(self):
        while True:
            print("\n📚 === MENU Cours ===")
            print("1️⃣  ➕ Ajouter un cours")
            print("2️⃣  📋 Afficher tous les cours")
            print("3️⃣  🔍 Rechercher par ID")
            print("4️⃣  ✏️  Modifier un cours")
            print("5️⃣  🗑️  Supprimer un cours")
            print("0️⃣  🔙 Retour")

            choix = input("🎯 Votre choix: ")

            if choix == "1":
                print("\n➕ Ajout d'un cours")
                self.add_interactive()

            elif choix == "2":
                print("\n📋 Liste des cours")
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
                  