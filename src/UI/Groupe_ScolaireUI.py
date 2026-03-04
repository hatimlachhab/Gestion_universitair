from DAOs.GroupeScolaireDAO import GroupeScolaireDAO
from Services.Annee_scolaireService import Annee_scolaireService
from Services.FiliereService import FiliereService
from Services.GroupeService import GroupeService
from Services.Groupe_ScolaireService import Groupe_ScolaireService
from tabulate import tabulate

from Services.NiveauService import NiveauService
from Services.SectionService import SectionService

class Groupe_ScolaireUI:
    def __init__(self, groupe_scolaire_service: Groupe_ScolaireService | None = None):
                if groupe_scolaire_service is None:
                    groupe_scolaire_dao = GroupeScolaireDAO()
                    niveau_service = NiveauService()
                    filiere_service = FiliereService()
                    section_service = SectionService()
                    groupe_service = GroupeService()
                    annee_scolaire_service = Annee_scolaireService()
                    self._service = Groupe_ScolaireService(
                        groupe_scolaire_dao,
                        niveau_service,
                        filiere_service,
                        section_service,
                        groupe_service,
                        annee_scolaire_service
                    )
                else:
                    self._service = groupe_scolaire_service
    
    def _afficher_niveaux(self):
        niveaux = self._service.get_all_niveaux()
        table = [[n.id, n.niveau] for n in niveaux]
        print(tabulate(table, ["ID", "Niveau"], tablefmt="pretty"))

    def _afficher_filieres(self):
        filieres = self._service.get_all_filieres()
        table = [[f.id, f.libelle] for f in filieres]
        print(tabulate(table, ["ID", "Filière"], tablefmt="pretty"))
    
    def _afficher_sections(self):
        sections = self._service.get_all_sections()
        table = [[s.id, s.section] for s in sections]
        print(tabulate(table, ["ID", "Section"], tablefmt="pretty"))

    def _afficher_groupes(self):
        groupes = self._service.get_all_groupes()
        table = [[g.id, g.groupe] for g in groupes]
        print(tabulate(table, ["ID", "Section", "Groupe"], tablefmt="pretty"))

    def _afficher_annees_scolaires(self):
        annees_scolaires = self._service.get_all_annees_scolaires()
        table = [[a.id, a.annee_scolaire] for a in annees_scolaires]
        print(tabulate(table, ["ID", "Année Scolaire"], tablefmt="pretty"))    

    def add_interactive(self) -> None:
        try:

            print("\n📘 Choisir un niveau :")
            self._afficher_niveaux()
            niveau_id = int(input("➡️ ID Niveau: "))

            print("\n📚 Choisir une filière :")
            self._afficher_filieres()
            filiere_id = int(input("➡️ ID Filière: "))
            
            print("\n🏫 Choisir une section :")
            self._afficher_sections()
            section_id = int(input("➡️ ID Section: "))

            print("\n🏫 Choisir un groupe :")
            self._afficher_groupes()
            groupe_id = int(input("➡️ ID Groupe: "))
            
            print("\n🏫 Choisir une annee scolaire :")
            self._afficher_annees_scolaires()
            annee_scolaire_id = int(input("➡️ ID Année Scolaire: "))



            groupe_scolaire = self._service.add_interactive(
                niveau_id, filiere_id, section_id,
                groupe_id, annee_scolaire_id
            )

            print(f"\n✅ Groupe scolaire (id :{groupe_scolaire.id}) ajouté avec succès.")

        except Exception as e:
            print(f"\n❌ Erreur: {e}")    

    def get_by_id(self, id: int) -> None:
        try:
            groupe_scolaire = self._service.get_by_id(id)
            Headers = ["ID", "Niveau", "Filière", "Section", "Groupe", "Année Scolaire"]
            table = [[
                groupe_scolaire.id,
                groupe_scolaire.niveau.niveau,
                groupe_scolaire.filiere.libelle,
                groupe_scolaire.section.section,
                groupe_scolaire.groupe.groupe,
                groupe_scolaire.annee_scolaire.annee_scolaire
            ]]
            print(tabulate(table, Headers, tablefmt="pretty"))
        except Exception as e:
            print(f"❌ Erreur: {e}")

    def get_all(self) -> None:
        try:
            groupes_scolaires = self._service.get_all()
            if not groupes_scolaires:
                print("⚠️ Aucun groupe scolaire trouvé.")
                return
            Headers = ["ID", "Niveau", "Filière", "Section", "Groupe", "Année Scolaire"]
            table = [
                [
                    e.id,
                    e.niveau.niveau,
                    e.filiere.libelle,
                    e.section.section,
                    e.groupe.groupe,
                    e.annee_scolaire.annee_scolaire
                ]
                for e in groupes_scolaires
            ]
            print(tabulate(table, Headers, tablefmt="pretty"))
        except Exception as e:
            print(f"❌ Erreur: {e}")

    def update_interactive(self) -> None:
        try:
            id = int(input("✏️ ID du groupe scolaire à modifier: "))
            groupe_scolaire = self._service.get_by_id(id)

            print("\n📋 Données actuelles :")
            self.get_by_id(id)

            print("\n🛠️ Que voulez-vous modifier ?")
            print("1️⃣  Niveau")
            print("2️⃣  Filière")
            print("3️⃣  Section")
            print("4️⃣  Groupe")
            print("5️⃣  Année scolaire")
            print("0️⃣  Terminer")

            while True:
                choix = input("🎯 Choix: ")

                if choix == "1":
                    print("\n📘 Liste des niveaux :")
                    self._afficher_niveaux()
                    niveau_id = int(input("➡️ ID Niveau: "))
                    groupe_scolaire.niveau = self._service.get_niveau_by_id(niveau_id)

                elif choix == "2":
                    print("\n📚 Liste des filières :")
                    self._afficher_filieres()
                    filiere_id = int(input("➡️ ID Filière: "))
                    groupe_scolaire.filiere = self._service.get_filiere_by_id(filiere_id)

                elif choix == "3":
                    print("\n🏫 Liste des sections :")
                    self._afficher_sections()
                    section_id = int(input("➡️ ID Section: "))
                    groupe_scolaire.section = self._service.get_section_by_id(section_id)

                elif choix == "4":
                    print("\n🏫 Liste des groupes :")
                    self._afficher_groupes()
                    groupe_id = int(input("➡️ ID Groupe: "))
                    groupe_scolaire.groupe = self._service.get_groupe_by_id(groupe_id)

                elif choix == "5":
                    print("\n🏫 Liste des années scolaires :")
                    self._afficher_annees_scolaires()
                    annee_scolaire_id = int(input("➡️ ID Année Scolaire: "))
                    groupe_scolaire.annee_scolaire = self._service.get_annee_scolaire_by_id(annee_scolaire_id)

                elif choix == "0":
                    break

                else:
                    print("⚠️ Choix invalide.")

            updated = self._service.update(groupe_scolaire)

            print("\n✅ Groupe scolaire mis à jour avec succès.")
            self.get_by_id(updated.id)

        except Exception as e:
            print(f"\n❌ Erreur: {e}")


    def delete(self) -> None:
        try:
            id = int(input("🗑️ id à supprimer: "))
            self._service.delete(id)
            print("✅ Groupe scolaire supprimé avec succès.")

        except Exception as e:
            print(f"❌ Erreur: {e}")

    def menu(self):
        while True:
            print("\n📚 === MENU Groupe Scolaire ===")
            print("1️⃣  ➕ Ajouter un groupe scolaire")
            print("2️⃣  📋 Afficher tous les groupes scolaires")
            print("3️⃣  🔍 Rechercher par ID")
            print("4️⃣  ✏️  Modifier un groupe scolaire")
            print("5️⃣  🗑️  Supprimer un groupe scolaire")
            print("0️⃣  🔙 Retour")

            choix = input("🎯 Votre choix: ")

            if choix == "1":
                print("\n➕ Ajout d'un groupe scolaire")
                self.add_interactive()

            elif choix == "2":
                print("\n📋 Liste des groupes scolaires")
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
                  