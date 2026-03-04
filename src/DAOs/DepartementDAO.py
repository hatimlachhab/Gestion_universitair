from DAOs.BaseRepository import BaseRepository
from Data.Database import Database
from Models.Departement import Departement
from typing import List

class DepartementDAO(BaseRepository[Departement]):

    def __init__(self):
        self.db = Database()

    def add(self, departement: Departement) -> Departement:
        with self.db.get_connection() as con:
            with con.cursor() as cursor:
                cursor.execute(
                    "INSERT INTO Departements (nom) VALUES (%s)",
                    (departement.nom,)
                )
                con.commit()
                departement.id = cursor.lastrowid

        return departement

    def get_by_id(self, entity_id: int) -> Departement | None:
        with self.db.get_connection() as con:
            with con.cursor(dictionary=True) as cursor:
                cursor.execute(
                    "SELECT * FROM Departements WHERE id = %s",
                    (entity_id,)
                )
                row = cursor.fetchone()

        return Departement.from_dict(row) if row else None

    def get_all(self) -> List[Departement]:
        with self.db.get_connection() as con:
            with con.cursor(dictionary=True) as cursor:
                cursor.execute("SELECT * FROM Departements")
                rows = cursor.fetchall()

        return [Departement.from_dict(row) for row in rows]

    def update(self, departement: Departement) -> Departement | None:
        with self.db.get_connection() as con:
            with con.cursor() as cursor:
                cursor.execute(
                    "UPDATE Departements SET nom = %s WHERE id = %s",
                    (departement.nom, departement.id)
                )
                con.commit()   

        return self.get_by_id(departement.id)

    def delete(self, entity_id: int) -> bool:
        with self.db.get_connection() as con:
            with con.cursor() as cursor:
                cursor.execute(
                    "DELETE FROM Departements WHERE id = %s",
                    (entity_id,)
                )
                con.commit()
                rowcount = cursor.rowcount

        return rowcount > 0

