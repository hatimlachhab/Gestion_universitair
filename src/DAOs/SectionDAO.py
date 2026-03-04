from DAOs.BaseRepository import BaseRepository
from Data.Database import Database
from Models.Section import Section
from typing import List

class SectionDAO(BaseRepository[Section]):

    def __init__(self):
        self.db = Database()

    def add(self, section: Section) -> Section:
        with self.db.get_connection() as con:
            with con.cursor() as cursor:
                cursor.execute(
                    "INSERT INTO Sections (section) VALUES (%s)",
                    (section.section,)
                )
                con.commit()
                section.id = cursor.lastrowid

        return section

    def get_by_id(self, entity_id: int) -> Section | None:
        with self.db.get_connection() as con:
            with con.cursor(dictionary=True) as cursor:
                cursor.execute(
                    "SELECT * FROM Sections WHERE id = %s",
                    (entity_id,)
                )
                row = cursor.fetchone()

        
        return Section.from_dict(row) if row else None


    def get_all(self) -> List[Section]:
        with self.db.get_connection() as con:
            with con.cursor(dictionary=True) as cursor:
                cursor.execute("SELECT * FROM Sections")
                rows = cursor.fetchall()
                
        return [Section.from_dict(row) for row in rows]



    def update(self, section: Section) -> Section | None:
        with self.db.get_connection() as con:
            with con.cursor() as cursor:
                cursor.execute(
                    "UPDATE Sections SET section = %s WHERE id = %s",
                    (section.section, section.id)
                )
                con.commit()   

        return self.get_by_id(section.id)


    def delete(self, entity_id: int) -> bool:
        with self.db.get_connection() as con:
            with con.cursor() as cursor:
                cursor.execute(
                    "DELETE FROM Sections WHERE id = %s",
                    (entity_id,)
                )
                con.commit()
                rowcount = cursor.rowcount

        return rowcount > 0


