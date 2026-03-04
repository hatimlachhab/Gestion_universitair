from UI.Annee_ScolaireUI import Annee_ScolaireUI
from UI.DepartementUI import DepartementUI
from UI.SpecialiteUI import SpecialiteUI
from UI.FiliereUI import FiliereUI
from UI.NiveauUI import NiveauUI
from UI.SectionUI import SectionUI
from UI.GroupeUI import GroupeUI
from UI.Groupe_ScolaireUI import Groupe_ScolaireUI
from UI.EtudiantUI import EtudiantUI
from UI.ProfesseurUI import ProfesseurUI
from UI.CoursUI import CoursUI
from UI.SalleUI import SalleUI
from UI.PolycopeUI import PolycopeUI


class MainMenu:

    @staticmethod
    def show_menu():
        print("\n" + "=" * 50)
        print("🎓  SYSTÈME DE GESTION SCOLAIRE")
        print("=" * 50)
        print("0️⃣ 1️⃣  📅  Gestion des Années Scolaires")
        print("0️⃣ 2️⃣  🏢  Gestion des Départements")
        print("0️⃣ 3️⃣  🧠  Gestion des Spécialités")
        print("0️⃣ 4️⃣  📚  Gestion des Filières")
        print("0️⃣ 5️⃣  🎯  Gestion des Niveaux")
        print("0️⃣ 6️⃣  🧩  Gestion des Sections")
        print("0️⃣ 7️⃣  👥  Gestion des Groupes")
        print("0️⃣ 8️⃣  🏫  Gestion des Groupes Scolaires")
        print("0️⃣ 9️⃣  👨‍🎓  Gestion des Étudiants")
        print("1️⃣ 0️⃣ 👨‍🏫  Gestion des Professeurs")
        print("1️⃣ 1️⃣ 📖  Gestion des Cours")
        print("1️⃣ 2️⃣ 🏛️  Gestion des Salles")
        print("1️⃣ 3️⃣ 📑  Gestion des Polycopés")
        print("0️⃣ 0️⃣ ❌  Quitter")
        print("=" * 50)

    @staticmethod
    def run():
        while True:
            MainMenu.show_menu()
            choix = input("👉 Choisissez une option : ")

            match choix:
                case "1":
                    Annee_ScolaireUI().menu()
                case "2":
                    DepartementUI().menu()
                case "3":
                    SpecialiteUI().menu()
                case "4":
                    FiliereUI().menu()
                case "5":
                    NiveauUI().menu()
                case "6":
                    SectionUI().menu()
                case "7":
                    GroupeUI().menu()
                case "8":
                    Groupe_ScolaireUI().menu()
                case "9":
                    EtudiantUI().menu()
                case "10":
                    ProfesseurUI().menu()
                case "11":
                    CoursUI().menu()
                case "12":
                    SalleUI().menu()
                case "13":
                    PolycopeUI().menu()
                case "0":
                    print("👋 Au revoir !")
                    break
                case _:
                    print("❌ Option invalide. Réessayez.")

if __name__ == "__main__":
    MainMenu.run()                    
