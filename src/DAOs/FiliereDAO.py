from DAOs.BaseRepository import BaseRepository
from Data.Database import Database
from Models.Filiere import Filiere
from typing import List


class FiliereDAO(BaseRepository[Filiere]):

    def __init__(self):
        self.db = Database()

    def add(self, filiere: Filiere) -> Filiere:
        with self.db.get_connection() as con:
            with con.cursor() as cursor:
                cursor.execute(
                    "INSERT INTO Filieres (libelle) VALUES (%s)",
                    (filiere.libelle,)
                )
                con.commit()
                filiere.id = cursor.lastrowid
                cursor.close()
                con.close()

        return filiere

    def get_by_id(self, entity_id: int) -> Filiere | None:
        with self.db.get_connection() as con:
            with con.cursor(dictionary=True) as cursor:
                cursor.execute(
                    "SELECT * FROM Filieres WHERE id = %s",
                    (entity_id,)
                )
                row = cursor.fetchone()

        return Filiere.from_dict(row) if row else None

    def get_all(self) -> List[Filiere]:
        with self.db.get_connection() as con:
            with con.cursor(dictionary=True) as cursor:
                cursor.execute("SELECT * FROM Filieres")
                rows = cursor.fetchall()

        return [Filiere.from_dict(row) for row in rows]

    def update(self, filiere: Filiere) -> Filiere | None:
        with self.db.get_connection() as con:
            with con.cursor() as cursor:
                cursor.execute(
                    "UPDATE Filieres SET libelle = %s WHERE id = %s",
                    (filiere.libelle, filiere.id)
                )
                con.commit()  

        return self.get_by_id(filiere.id)

    def delete(self, entity_id: int) -> bool:
        with self.db.get_connection() as con:
            with con.cursor() as cursor:
                cursor.execute(
                    "DELETE FROM Filieres WHERE id = %s",
                    (entity_id,)
                )
                con.commit()
                rowcount = cursor.rowcount
        
        return rowcount > 0

