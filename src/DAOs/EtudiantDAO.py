from DAOs.BaseRepository import BaseRepository
from DAOs.FiliereDAO import FiliereDAO
from DAOs.GroupeScolaireDAO import GroupeScolaireDAO
from DAOs.NiveauDAO import NiveauDAO
from Data.Database import Database
from Models.Etudiant import Etudiant
from typing import List


class EtudiantDAO(BaseRepository[Etudiant]):

    def __init__(self):
        self.db = Database()

    def add(self, etudiant: Etudiant) -> Etudiant:
        with self.db.get_connection() as con:
            with con.cursor() as cursor:
                cursor.execute(
                    "INSERT INTO Etudiants (cin, prenom, nom, date_naissance, email, phone, adresse, niveau_id, filiere_id, groupe_scolaire_id) VALUES (%s, %s, %s, %s, %s, %s, %s, %s, %s, %s)",
                    (etudiant.cin, etudiant.prenom, etudiant.nom, etudiant.date_naissance, etudiant.email, etudiant.telephone, etudiant.adresse, etudiant.niveau.id, etudiant.filiere.id, etudiant.groupe_scolaire.id)
                )
                con.commit()

        return etudiant
    
    def count_by_groupe(self, groupe_id: int) -> int:
        with self.db.get_connection() as con:
            with con.cursor() as cursor:
                cursor.execute(
                    "SELECT COUNT(*) FROM Etudiants WHERE groupe_scolaire_id = %s",
                    (groupe_id,)
                )
                result = cursor.fetchone()

        return result[0] if result else 0

    def get_by_id(self, cin: str) -> Etudiant | None:
        with self.db.get_connection() as con:
            with con.cursor(dictionary=True) as cursor:
                cursor.execute("SELECT * FROM Etudiants WHERE cin = %s", (cin,))
                row = cursor.fetchone()

        if row is None:
            return None

        groupe_scolaire = GroupeScolaireDAO().get_by_id(row["groupe_scolaire_id"])
        niveau = NiveauDAO().get_by_id(row["niveau_id"])
        filiere = FiliereDAO().get_by_id(row["filiere_id"])
                
        return Etudiant(
            cin=row["cin"],
            prenom=row["prenom"],
            nom=row["nom"],
            date_naissance=str(row["date_naissance"]),
            email=row["email"],
            telephone=row["phone"],
            adresse=row["adresse"],
            niveau=niveau,
            filiere=filiere,
            groupe_scolaire=groupe_scolaire
        )

    def get_all(self) -> List[Etudiant]:
        with self.db.get_connection() as con:
            with con.cursor(dictionary=True) as cursor:
                cursor.execute("SELECT * FROM Etudiants")
                rows = cursor.fetchall()

        if not rows:
            return []

        resultat = []
    
        for row in rows:
            groupe_scolaire = GroupeScolaireDAO().get_by_id(row["groupe_scolaire_id"])
            niveau = NiveauDAO().get_by_id(row["niveau_id"])
            filiere = FiliereDAO().get_by_id(row["filiere_id"])
            
            etudiant = Etudiant(
                cin=row["cin"],
                prenom=row["prenom"],
                nom=row["nom"],
                date_naissance=str(row["date_naissance"]),
                email=row["email"],
                telephone=row["phone"],
                adresse=row["adresse"],
                niveau=niveau,
                filiere=filiere,
                groupe_scolaire=groupe_scolaire
            )

            resultat.append(etudiant)

        return resultat

    def update(self, etudiant: Etudiant) -> Etudiant | None:

        with self.db.get_connection() as con:
            with con.cursor() as cursor:
                cursor.execute(
                    """
                    UPDATE Etudiants
                    SET prenom = %s,
                        nom = %s,
                        date_naissance = %s,
                        email = %s,
                        phone = %s,
                        adresse = %s,
                        niveau_id = %s,
                        filiere_id = %s,
                        groupe_scolaire_id = %s
                    WHERE cin = %s
                    """,
                    (
                        etudiant.prenom,
                        etudiant.nom,
                        etudiant.date_naissance,
                        etudiant.email,
                        etudiant.telephone,
                        etudiant.adresse,
                        etudiant.niveau.id,
                        etudiant.filiere.id,
                        etudiant.groupe_scolaire.id,
                        etudiant.cin
                    )
                )
                con.commit()

        return self.get_by_id(etudiant.cin)



    def delete(self, cin: str) -> bool:
        with self.db.get_connection() as con:
            with con.cursor() as cursor:
                cursor.execute(
                    "DELETE FROM Etudiants WHERE cin = %s",
                    (cin,)
                )
                con.commit()
                rowcount = cursor.rowcount
        
        return rowcount > 0


