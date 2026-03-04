from DAOs.BaseRepository import BaseRepository
from Data.Database import Database
from Models.Specialite import Specialite
from typing import List

class SpecialiteDAO(BaseRepository[Specialite]):

    def __init__(self):
        self.db = Database()

    def add(self, specialite: Specialite) -> Specialite:
        with self.db.get_connection() as con:
            with con.cursor() as cursor:
                cursor.execute(
                    "INSERT INTO Specialites (specialite) VALUES (%s)",
                    (specialite.specialite,)
                )
                con.commit()
                specialite.id = cursor.lastrowid

        return specialite


    def get_by_id(self, entity_id: int) -> Specialite | None:
        with self.db.get_connection() as con:
            with con.cursor(dictionary=True) as cursor:
                cursor.execute(
                    "SELECT * FROM Specialites WHERE id = %s",
                    (entity_id,)
                )
                row = cursor.fetchone()

        return Specialite.from_dict(row) if row else None


    def get_all(self) -> List[Specialite]:
        with self.db.get_connection() as con:
            with con.cursor(dictionary=True) as cursor:
                cursor.execute("SELECT * FROM Specialites")
                rows = cursor.fetchall()

        return [Specialite.from_dict(row) for row in rows]



    def update(self, specialite: Specialite) -> Specialite:
        with self.db.get_connection() as con:
            with con.cursor() as cursor:
                cursor.execute(
                    "UPDATE Specialites SET specialite = %s WHERE id = %s",
                    (specialite.specialite, specialite.id)
                )
                con.commit()
        
        return self.get_by_id(specialite.id)



    def delete(self, entity_id: int) -> bool:
        with self.db.get_connection() as con:
            with con.cursor() as cursor:
                cursor.execute(
                    "DELETE FROM Specialites WHERE id = %s",
                    (entity_id,)
                )
                con.commit()
                rowcount = cursor.rowcount

        
        return rowcount > 0

                


