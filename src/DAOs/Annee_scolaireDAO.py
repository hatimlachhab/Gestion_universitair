from DAOs.BaseRepository import BaseRepository
from Data.Database import Database
from Models.Annee_Scolaire import Annee_Scolaire
from typing import List


class Annee_ScolaireDAO(BaseRepository[Annee_Scolaire]):

    def __init__(self):
        self.db = Database()

    def add(self, annee: Annee_Scolaire) -> Annee_Scolaire:
        with self.db.get_connection() as con:
            with con.cursor() as cursor:
                cursor.execute(
                    "INSERT INTO AnneesScolaires (annee_scolaire) VALUES (%s)",
                    (annee.annee_scolaire,)
                )
                con.commit()
                annee.id = cursor.lastrowid

        return annee

    def get_by_id(self, entity_id: int) -> Annee_Scolaire | None:
        with self.db.get_connection() as con:
            with con.cursor(dictionary=True) as cursor:
                cursor.execute(
                    "SELECT * FROM AnneesScolaires WHERE id = %s",
                    (entity_id,)
                )
                row = cursor.fetchone()

        return Annee_Scolaire.from_dict(row) if row else None

    def get_all(self) -> List[Annee_Scolaire]:
        with self.db.get_connection() as con:
            with con.cursor(dictionary=True) as cursor:
                cursor.execute("SELECT * FROM AnneesScolaires")
                rows = cursor.fetchall()

        return [Annee_Scolaire.from_dict(row) for row in rows]

    def update(self, annee: Annee_Scolaire) -> Annee_Scolaire | None:
        with self.db.get_connection() as con:
            with con.cursor() as cursor:
                cursor.execute(
                    "UPDATE AnneesScolaires SET annee_scolaire = %s WHERE id = %s",
                    (annee.annee_scolaire, annee.id)
                )
                con.commit()
 
        return self.get_by_id(annee.id)

    def delete(self, entity_id: int) -> bool:
        with self.db.get_connection() as con:
            with con.cursor() as cursor:
                cursor.execute(
                    "DELETE FROM AnneesScolaires WHERE id = %s",
                    (entity_id,)
                )
                con.commit()
                rowcount = cursor.rowcount
                
        return rowcount > 0
