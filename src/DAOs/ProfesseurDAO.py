from DAOs.BaseRepository import BaseRepository

from Data.Database import Database
from Models.Departement import Departement
from Models.Professeur import Professeur
from typing import List

from Models.Specialite import Specialite

class ProfesseurDAO(BaseRepository[Professeur]):

    def __init__(self):
        self.db = Database()

    def add(self, professeur: Professeur) -> Professeur:
        with self.db.get_connection() as con:
            with con.cursor() as cursor:
                cursor.execute(
                    "INSERT INTO Professeurs (cin, prenom, nom, date_naissance, email, phone, adresse, departement_id, specialite_id, date_embauche) VALUES (%s, %s, %s, %s, %s, %s, %s, %s, %s, %s)",
                    (professeur.cin, professeur.prenom, professeur.nom, professeur.date_naissance, professeur.email, professeur.telephone, professeur.adresse, professeur.departement.id, professeur.specialite.id, professeur.date_embauche)
                )
                con.commit()

        return professeur

    def get_by_id(self, cin: str) -> Professeur | None:
        with self.db.get_connection() as con:
            with con.cursor(dictionary=True) as cursor:
                cursor.execute("""
                SELECT p.*, 
                       d.id as departement_id, d.nom as departement_nom,
                       s.id as specialite_id, s.specialite as specialite_nom
                FROM Professeurs p
                JOIN Departements d ON p.departement_id = d.id
                JOIN Specialites s ON p.specialite_id = s.id
                WHERE p.cin = %s
            """, (cin,))
                row = cursor.fetchone()

        if row is None:
            return None
        
        return Professeur(
            cin=row["cin"],
            prenom=row["prenom"],
            nom=row["nom"],
            date_naissance=str(row["date_naissance"]),
            email=row["email"],
            telephone=row["phone"],
            adresse=row["adresse"],
            departement=Departement(id=row["departement_id"], nom=row["departement_nom"]),
            specialite=Specialite(id=row["specialite_id"], specialite=row["specialite_nom"]),
            date_embauche=str(row["date_embauche"])
        )

    def get_all(self) -> List[Professeur]:
        with self.db.get_connection() as con:
            with con.cursor(dictionary=True) as cursor:
                cursor.execute("""
                    SELECT p.*, 
                        d.id as departement_id, d.nom as departement_nom,
                        s.id as specialite_id, s.specialite as specialite_nom
                    FROM Professeurs p
                    JOIN Departements d ON p.departement_id = d.id
                    JOIN Specialites s ON p.specialite_id = s.id
                """)
                rows = cursor.fetchall()

        if not rows:
            return []
        
        resultat = []
        for row in rows:
            resultat.append(Professeur(
                cin=row["cin"],
                prenom=row["prenom"],
                nom=row["nom"],
                date_naissance=str(row["date_naissance"]),
                email=row["email"],
                telephone=row["phone"],
                adresse=row["adresse"],
                departement=Departement(id=row["departement_id"], nom=row["departement_nom"]),
                specialite=Specialite(id=row["specialite_id"], specialite=row["specialite_nom"]),
                date_embauche=str(row["date_embauche"])
            ))
        return resultat

    def update(self, professeur: Professeur) -> Professeur | None:

        with self.db.get_connection() as con:
            with con.cursor() as cursor:
                cursor.execute(
                    """
                    UPDATE Professeurs
                    SET prenom = %s,
                        nom = %s,
                        date_naissance = %s,
                        email = %s,
                        phone = %s,
                        adresse = %s,
                        departement_id = %s,
                        specialite_id = %s,
                        date_embauche = %s
                    WHERE cin = %s
                    """,
                    (
                        professeur.prenom,
                        professeur.nom,
                        professeur.date_naissance,
                        professeur.email,
                        professeur.telephone,
                        professeur.adresse,
                        professeur.departement.id,
                        professeur.specialite.id,
                        professeur.date_embauche,
                        professeur.cin
                    )
                )
                con.commit()

        return self.get_by_id(professeur.cin)



    def delete(self, cin: str) -> bool:
        with self.db.get_connection() as con:
            with con.cursor() as cursor:
                cursor.execute(
                    "DELETE FROM Professeurs WHERE cin = %s",
                    (cin,)
                )
                con.commit()
                rowcount = cursor.rowcount
        
        return rowcount > 0


