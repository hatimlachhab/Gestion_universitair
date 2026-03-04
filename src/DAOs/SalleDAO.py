from DAOs.BaseRepository import BaseRepository
from Data.Database import Database
from Models.Departement import Departement
from Models.Salle import Salle
from typing import List

class SalleDAO(BaseRepository[Salle]):

    def __init__(self):
        self.db = Database()

    def add(self, salle: Salle) -> Salle:
        with self.db.get_connection() as con:
            with con.cursor() as cursor:
                cursor.execute(
                    "INSERT INTO Salles (N_salle, departement_id) VALUES (%s, %s)",
                    (salle.N_salle, salle.departement.id)
                )
                con.commit()
                salle.id = cursor.lastrowid

        return salle

    def get_by_id(self, entity_id: int) -> Salle | None:
        with self.db.get_connection() as con:
            with con.cursor(dictionary=True) as cursor:
                cursor.execute("""
                    SELECT s.*, 
                        d.id as departement_id, d.nom as departement_nom
                    FROM Salles s
                    JOIN Departements d ON s.departement_id = d.id
                    WHERE s.id = %s
                """, (entity_id,))
                row = cursor.fetchone()

        if row is None:
            return None
        
        departement = Departement(
            id=row["departement_id"],
            nom=row["departement_nom"]
        )

        return Salle(
            id=row["id"],
            N_salle=row["N_salle"],
            departement=departement
        )

    def get_all(self) -> List[Salle]:
        with self.db.get_connection() as con:
            with con.cursor(dictionary=True) as cursor:
                cursor.execute("""
                    SELECT s.*, 
                        d.id as departement_id, d.nom as departement_nom
                    FROM Salles s
                    JOIN Departements d ON s.departement_id = d.id
                """)
                rows = cursor.fetchall()

        if not rows:
            return []
        
        resultat = []
        for row in rows:
            departement = Departement(
                id=row["departement_id"],
                nom=row["departement_nom"]
            )
            resultat.append(Salle(
                id=row["id"],
                N_salle=row["N_salle"],
                departement=departement
            ))
        return resultat

    def update(self, salle: Salle) -> Salle | None:
        with self.db.get_connection() as con:
            with con.cursor() as cursor:
                cursor.execute(
                    """
                    UPDATE Salles
                    SET N_salle = %s, departement_id = %s
                    WHERE id = %s""",
                    (salle.N_salle, salle.departement.id, salle.id)
                )
                con.commit()
 

        return self.get_by_id(salle.id)

    def delete(self, entity_id: int) -> bool:
        with self.db.get_connection() as con:
            with con.cursor() as cursor:
                cursor.execute(
                    "DELETE FROM Salles WHERE id = %s",
                    (entity_id,)
                )
                con.commit()
                rowcount = cursor.rowcount
        
        return rowcount > 0


