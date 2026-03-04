from DAOs.BaseRepository import BaseRepository
from Data.Database import Database
from Models.Niveau import Niveau
from typing import List

class NiveauDAO(BaseRepository[Niveau]):

    def __init__(self):
        self.db = Database()

    def add(self, niveau: Niveau) -> Niveau:
        with self.db.get_connection() as con:
            with con.cursor() as cursor:
                cursor.execute(
                    "INSERT INTO Niveaux (niveau) VALUES (%s)",
                    (niveau.niveau,)
                )
                con.commit()
                niveau.id = cursor.lastrowid

        return niveau

    def get_by_id(self, entity_id: int) -> Niveau | None:
        with self.db.get_connection() as con:
            with con.cursor(dictionary=True) as cursor:
                cursor.execute(
                    "SELECT * FROM Niveaux WHERE id = %s",
                    (entity_id,)
                )
                row = cursor.fetchone()

        return Niveau.from_dict(row) if row else None

    def get_all(self) -> List[Niveau]:
        with self.db.get_connection() as con:
            with con.cursor(dictionary=True) as cursor:
                cursor.execute("SELECT * FROM Niveaux")
                rows = cursor.fetchall()

        return [Niveau.from_dict(row) for row in rows]

    def update(self, niveau: Niveau) -> Niveau | None:
        with self.db.get_connection() as con:
            with con.cursor() as cursor:
                cursor.execute(
                    "UPDATE Niveaux SET niveau = %s WHERE id = %s",
                    (niveau.niveau, niveau.id)
                )
                con.commit()   

        return self.get_by_id(niveau.id)

    def delete(self, entity_id: int) -> bool:
        with self.db.get_connection() as con:
            with con.cursor() as cursor:
                cursor.execute(
                    "DELETE FROM Niveaux WHERE id = %s",
                    (entity_id,)
                )
                con.commit()
                rowcount = cursor.rowcount
        
        return rowcount > 0

