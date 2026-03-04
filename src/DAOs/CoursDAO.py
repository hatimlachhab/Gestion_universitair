from DAOs.BaseRepository import BaseRepository
from DAOs.GroupeScolaireDAO import GroupeScolaireDAO
from DAOs.PolycopeDAO import PolycopeDAO
from DAOs.ProfesseurDAO import ProfesseurDAO
from DAOs.SalleDAO import SalleDAO
from Data.Database import Database
from Models.Cours import Cours
from typing import List

class CoursDAO(BaseRepository[Cours]):

    def __init__(self):
        self.db = Database()

    def add(self, cours: Cours) -> Cours:
        with self.db.get_connection() as con:
            with con.cursor() as cursor:
                cursor.execute(
                    "INSERT INTO Cours (matiere, date_cours, duree, groupe_scolaire_id, cin_professeur, id_polycope, id_salle) VALUES (%s, %s, %s, %s, %s, %s, %s)",
                    (cours.matiere, cours.date_cours, cours.duree, cours.groupe_scolaire.id, cours.professeur.cin, cours.polycope.id, cours.salle.id)
                )
                con.commit()
                cours.id = cursor.lastrowid

        return cours

    def get_by_id(self, entity_id: int) -> Cours | None:
        with self.db.get_connection() as con:
            with con.cursor(dictionary=True) as cursor:
                cursor.execute(
                    "SELECT * FROM Cours WHERE id = %s",
                    (entity_id,)
                )
                row = cursor.fetchone()

        if row is None:
            return None
        
        groupe_scolaire = GroupeScolaireDAO().get_by_id(row["groupe_scolaire_id"])
        professeur = ProfesseurDAO().get_by_id(row["cin_professeur"])
        polycope = PolycopeDAO().get_by_id(row["id_polycope"])
        salle = SalleDAO().get_by_id(row["id_salle"])
        return Cours(
            matiere=row["matiere"],
            date_cours=str(row["date_cours"]),
            duree=row["duree"],
            groupe_scolaire=groupe_scolaire,
            professeur=professeur,
            polycope=polycope,
            salle=salle,
            id=row["id"]
        )

    def get_all(self) -> List[Cours]:
        with self.db.get_connection() as con:
            with con.cursor(dictionary=True) as cursor:
                cursor.execute("SELECT * FROM Cours")
                rows = cursor.fetchall()

        if not rows:
            return []
        
        resultat = []
        for row in rows:
            groupe_scolaire = GroupeScolaireDAO().get_by_id(row["groupe_scolaire_id"])
            professeur = ProfesseurDAO().get_by_id(row["cin_professeur"])
            polycope = PolycopeDAO().get_by_id(row["id_polycope"])
            salle = SalleDAO().get_by_id(row["id_salle"])
            resultat.append(Cours(
                matiere=row["matiere"],
                date_cours=str(row["date_cours"]),
                duree=row["duree"],
                groupe_scolaire=groupe_scolaire,
                professeur=professeur,
                polycope=polycope,
                salle=salle,
                id=row["id"]
            ))

        return resultat

    def update(self, cours: Cours) -> Cours | None:

        with self.db.get_connection() as con:
            with con.cursor() as cursor:
                cursor.execute(
                    """
                    UPDATE Cours
                    SET matiere = %s,
                        date_cours = %s,
                        duree = %s,
                        groupe_scolaire_id = %s,
                        cin_professeur = %s,
                        id_polycope = %s,
                        id_salle = %s
                    WHERE id = %s
                    """,
                    (
                        cours.matiere,
                        cours.date_cours,
                        cours.duree,
                        cours.groupe_scolaire.id,
                        cours.professeur.cin,
                        cours.polycope.id,
                        cours.salle.id,
                        cours.id
                    )
                )
                con.commit()

        return self.get_by_id(cours.id)

    def delete(self, entity_id: int) -> bool:
        with self.db.get_connection() as con:
            with con.cursor() as cursor:
                cursor.execute(
                    "DELETE FROM Cours WHERE id = %s",
                    (entity_id,)
                )
                con.commit()
                rowcount = cursor.rowcount
                
        return rowcount > 0


