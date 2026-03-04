from DAOs.Annee_scolaireDAO import Annee_ScolaireDAO
from DAOs.EtudiantDAO import EtudiantDAO
from DAOs.FiliereDAO import FiliereDAO
from DAOs.GroupeDAO import GroupeDAO
from DAOs.GroupeScolaireDAO import GroupeScolaireDAO
from DAOs.NiveauDAO import NiveauDAO
from DAOs.SectionDAO import SectionDAO
from Services.Annee_scolaireService import Annee_scolaireService
from Services.EtudiantService import EtudiantService
from tabulate import tabulate

from Services.FiliereService import FiliereService
from Services.GroupeService import GroupeService
from Services.Groupe_ScolaireService import Groupe_ScolaireService
from Services.NiveauService import NiveauService
from Services.SectionService import SectionService

class EtudiantUI:
    def __init__(self, etudiant_service: EtudiantService | None = None):
        # Créer les DAO de base
        etudiant_dao = EtudiantDAO()
        groupe_scolaire_dao = GroupeScolaireDAO()
        niveau_dao = NiveauDAO()
        filiere_dao = FiliereDAO()
        groupe_dao = GroupeDAO()
        section_dao = SectionDAO()
        annee_dao = Annee_ScolaireDAO()
        
        # Créer les services nécessaires
        niveau_service = NiveauService(niveau_dao)
        filiere_service = FiliereService(filiere_dao)
        groupe_service = GroupeService(groupe_dao)
        section_service = SectionService(section_dao)
        annee_service = Annee_scolaireService(annee_dao)
        
        groupe_scolaire_service = Groupe_ScolaireService(
            groupe_scolaire_dao,
            niveau_service,
            filiere_service,
            section_service,
            groupe_service,
            annee_service
        )
        
        # Créer le service principal
        self._service = etudiant_service or EtudiantService(
            etudiant_dao,
            niveau_service,
            filiere_service,
            groupe_scolaire_service
        )

    def _afficher_niveaux(self):
        niveaux = self._service.get_all_niveaux()
        table = [[n.id, n.niveau] for n in niveaux]
        print(tabulate(table, ["ID", "Niveau"], tablefmt="pretty"))

    def _afficher_filieres(self):
        filieres = self._service.get_all_filieres()
        table = [[f.id, f.libelle] for f in filieres]
        print(tabulate(table, ["ID", "Filière"], tablefmt="pretty"))

    def _afficher_groupe_scolaires(self, niveau_id: int = None, filiere_id: int = None):
        groupe_scolaires = self._service.get_all_groupe_scolaires()
        if niveau_id is not None and filiere_id is not None:
            groupe_scolaires = [g for g in groupe_scolaires if g.niveau.id == niveau_id and g.filiere.id == filiere_id]
        
        if not groupe_scolaires:
            print("⚠️ Aucun groupe scolaire trouvé pour ce niveau.")
            return

        table = []
        for g in groupe_scolaires:
            nb_etudiants = self._service.count_students_by_groupe(g.id)
            table.append([
                g.id,
                g.niveau.niveau,
                g.filiere.libelle,
                g.section.section,
                g.groupe.groupe,
                g.annee_scolaire.annee_scolaire,
                nb_etudiants
            ])
        print(tabulate(table, ["ID", "Niveau", "Filiere", "Section", "Groupe", "Année Scolaire", "Nb Etudiants"], tablefmt="pretty"))
    
    def add_interactive(self) -> None:
        try:
            cin = input("🆔 CIN: ").strip()
            prenom = input("👤 Prénom: ").strip()
            nom = input("👤 Nom: ").strip()
            date_naissance = input("📅 Date de naissance (YYYY-MM-DD): ").strip()
            email = input("📧 Email: ").strip()
            telephone = input("📞 Téléphone: ").strip()
            adresse = input("🏠 Adresse: ").strip()

            print("\n📘 Choisir un niveau :")
            self._afficher_niveaux()
            niveau_id = int(input("➡️ ID Niveau: "))

            print("\n📚 Choisir une filière :")
            self._afficher_filieres()
            filiere_id = int(input("➡️ ID Filière: "))

            print("\n🏫 Choisir un groupe scolaire :")
            self._afficher_groupe_scolaires(niveau_id=niveau_id, filiere_id=filiere_id)
            groupe_id = int(input("➡️ ID Groupe: "))

            etudiant = self._service.add_interactive(
                cin, prenom, nom, date_naissance,
                email, telephone, adresse,
                niveau_id, filiere_id, groupe_id
            )

            print(f"\n✅ Étudiant '{etudiant.nom} {etudiant.prenom}' ajouté avec succès.")

        except Exception as e:
            print(f"\n❌ Erreur: {e}")    

    def get_by_id(self, cin: str) -> None:
        try:
            etudiant = self._service.get_by_id(cin)
            Headers = ["CIN", "Prénom", "Nom", "Date de naissance",
                      "Email", "Téléphone", "Adresse", "Niveau",
                      "Filière", "Groupe_scolaire"]
            table = [[
                etudiant.cin,
                etudiant.prenom,
                etudiant.nom,
                etudiant.date_naissance,
                etudiant.email,
                etudiant.telephone,
                etudiant.adresse,
                etudiant.niveau.id,
                etudiant.filiere.id,
                etudiant.groupe_scolaire.id
            ]]
            print(tabulate(table, Headers, tablefmt="pretty"))
        except Exception as e:
            print(f"❌ Erreur: {e}")

    def get_all(self) -> None:
        try:
            etudiants = self._service.get_all()
            if not etudiants:
                print("⚠️ Aucun étudiant trouvé.")
                return
            Headers = ["CIN", "Prénom", "Nom", "Date de naissance",
                    "Email", "Téléphone", "Adresse", "Niveau",
                    "Filière", "Groupe scolaire"]
            table = [
                [
                    e.cin,
                    e.prenom,
                    e.nom,
                    e.date_naissance,
                    e.email,
                    e.telephone,
                    e.adresse,
                    e.niveau.id,
                    e.filiere.id,
                    e.groupe_scolaire.id
                ]
                for e in etudiants
            ]
            print(tabulate(table, Headers, tablefmt="pretty"))
        except Exception as e:
            print(f"❌ Erreur: {e}")

    def update_interactive(self) -> None:
        try:
            cin = input("✏️ CIN de l'étudiant à modifier: ").strip()
            etudiant = self._service.get_by_id(cin)

            print("\n📋 Données actuelles :")
            self.get_by_id(cin)

            print("\n🛠️ Que voulez-vous modifier ?")
            print("1️⃣  Prénom")
            print("2️⃣  Nom")
            print("3️⃣  Date de naissance")
            print("4️⃣  Email")
            print("5️⃣  Téléphone")
            print("6️⃣  Adresse")
            print("7️⃣  Niveau")
            print("8️⃣  Filière")
            print("9️⃣  Groupe scolaire")
            print("0️⃣  Terminer")

            while True:
                choix = input("🎯 Choix: ")

                if choix == "1":
                    etudiant.prenom = input("📝 Nouveau prénom: ").strip()

                elif choix == "2":
                    etudiant.nom = input("📝 Nouveau nom: ").strip()

                elif choix == "3":
                    etudiant.date_naissance = input("📝 Nouvelle date (YYYY-MM-DD): ").strip()

                elif choix == "4":
                    etudiant.email = input("📝 Nouvel email: ").strip()

                elif choix == "5":
                    etudiant.telephone = input("📝 Nouveau téléphone: ").strip()

                elif choix == "6":
                    etudiant.adresse = input("📝 Nouvelle adresse: ").strip()

                elif choix == "7":
                    print("\n📘 Liste des niveaux :")
                    self._afficher_niveaux()
                    niveau_id = int(input("➡️ ID Niveau: "))
                    etudiant.niveau = self._service.get_niveau_by_id(niveau_id)

                elif choix == "8":
                    print("\n📚 Liste des filières :")
                    self._afficher_filieres()
                    filiere_id = int(input("➡️ ID Filière: "))
                    etudiant.filiere = self._service.get_filiere_by_id(filiere_id)

                elif choix == "9":
                    print("\n🏫 Liste des groupes :")
                    self._afficher_groupe_scolaires()
                    groupe_id = int(input("➡️ ID Groupe: "))
                    etudiant.groupe_scolaire = self._service.get_groupeScolaire_by_id(groupe_id)

                elif choix == "0":
                    break

                else:
                    print("⚠️ Choix invalide.")

            updated = self._service.update(etudiant)

            print("\n✅ Étudiant mis à jour avec succès.")
            self.get_by_id(updated.cin)

        except Exception as e:
            print(f"\n❌ Erreur: {e}")

    def delete(self) -> None:
        try:
            cin = input("🗑️ CIN à supprimer: ")
            self._service.delete(cin)
            print("✅ Étudiant supprimé avec succès.")

        except Exception as e:
            print(f"❌ Erreur: {e}")

    def menu(self):
        while True:
            print("\n📚 === MENU Étudiant ===")
            print("1️⃣  ➕ Ajouter un étudiant")
            print("2️⃣  📋 Afficher tous les étudiants")
            print("3️⃣  🔍 Rechercher par CIN")
            print("4️⃣  ✏️  Modifier un étudiant")
            print("5️⃣  🗑️  Supprimer un étudiant")
            print("0️⃣  🔙 Retour")

            choix = input("🎯 Votre choix: ")

            if choix == "1":
                print("\n➕ Ajout d'un étudiant")
                self.add_interactive()

            elif choix == "2":
                print("\n📋 Liste des étudiants")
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
                  