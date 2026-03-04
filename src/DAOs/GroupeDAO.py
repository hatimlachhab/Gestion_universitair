from DAOs.BaseRepository import BaseRepository
from Data.Database import Database
from Models.Groupe import Groupe
from typing import List


class GroupeDAO(BaseRepository[Groupe]):

    def __init__(self):
        self.db = Database()

    def add(self, groupe: Groupe) -> Groupe:
        with self.db.get_connection() as con:
            with con.cursor() as cursor:
                cursor.execute(
                    "INSERT INTO Groupes (groupe) VALUES (%s)",
                    (groupe.groupe,)
                )
                con.commit()
                groupe.id = cursor.lastrowid

        return groupe

    def get_by_id(self, entity_id: int) -> Groupe | None:
        with self.db.get_connection() as con:
            with con.cursor(dictionary=True) as cursor:
                cursor.execute(
                    "SELECT * FROM Groupes WHERE id = %s",
                    (entity_id,)
                )
                row = cursor.fetchone()


        return Groupe.from_dict(row) if row else None

    def get_all(self) -> List[Groupe]:
        with self.db.get_connection() as con:
            with con.cursor(dictionary=True) as cursor:
                cursor.execute("SELECT * FROM Groupes")
                rows = cursor.fetchall()

        return [Groupe.from_dict(row) for row in rows]

    def update(self, groupe: Groupe) -> Groupe | None:
        with self.db.get_connection() as con:
            with con.cursor() as cursor:
                cursor.execute(
                    "UPDATE Groupes SET groupe = %s WHERE id = %s",
                    (groupe.groupe, groupe.id)
                )
                con.commit()   

        return self.get_by_id(groupe.id)

    def delete(self, entity_id: int) -> bool:
        with self.db.get_connection() as con:
            with con.cursor() as cursor:
                cursor.execute(
                    "DELETE FROM Groupes WHERE id = %s",
                    (entity_id,)
                )
                con.commit()
                rowcount = cursor.rowcount
        
        return rowcount > 0
