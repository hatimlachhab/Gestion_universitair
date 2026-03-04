from DAOs.FiliereDAO import FiliereDAO

from DAOs.BaseRepository import BaseRepository
from Data.Database import Database
from Models.Annee_Scolaire import Annee_Scolaire
from Models.Filiere import Filiere
from Models.Groupe import Groupe
from Models.GroupeScolaire import GroupeScolaire
from typing import List

from Models.Niveau import Niveau
from Models.Section import Section

class GroupeScolaireDAO(BaseRepository[GroupeScolaire]):

    def __init__(self):
        self.db = Database()

    def add(self, groupe_scolaire: GroupeScolaire) -> GroupeScolaire:
        with self.db.get_connection() as con:
            with con.cursor() as cursor:
                cursor.execute(
                    "INSERT INTO GroupeScolaires (niveau_id, filiere_id, section_id, groupe_id, annee_scolaire_id) VALUES (%s, %s, %s, %s, %s)",
                    (groupe_scolaire.niveau.id,groupe_scolaire.filiere.id,groupe_scolaire.section.id,groupe_scolaire.groupe.id,groupe_scolaire.annee_scolaire.id)
                )
                con.commit()
                groupe_scolaire.id = cursor.lastrowid

        return groupe_scolaire

    def get_by_id(self, entity_id: int) -> GroupeScolaire | None:
        with self.db.get_connection() as con:
            with con.cursor(dictionary=True) as cursor:
                cursor.execute("""
                    SELECT gs.*, 
                        n.id as niveau_id, n.niveau as niveau_nom,
                        f.id as filiere_id, f.libelle as filiere_nom,
                        s.id as section_id, s.section as section_nom,           
                        g.id as groupe_id, g.groupe as groupe_nom,
                        a.id as annee_scolaire_id, a.annee_scolaire as annee_scolaire_annee

                    FROM GroupeScolaires gs
                    JOIN Niveaux n ON gs.niveau_id = n.id
                    JOIN Filieres f ON gs.filiere_id = f.id
                    JOIN Sections s ON gs.section_id = s.id
                    JOIN Groupes g ON gs.groupe_id = g.id
                    JOIN AnneesScolaires a ON gs.annee_scolaire_id = a.id
                    WHERE gs.id = %s
                    """, (entity_id,))
                row = cursor.fetchone()


        if row is None:
            return None

        return GroupeScolaire(
            niveau=Niveau(id=row["niveau_id"], niveau=row["niveau_nom"]),
            filiere=Filiere(id=row["filiere_id"], libelle=row["filiere_nom"]),
            section=Section(id=row["section_id"], section=row["section_nom"]),
            groupe=Groupe(id=row["groupe_id"], groupe=row["groupe_nom"]),
            annee_scolaire=Annee_Scolaire(id=row["annee_scolaire_id"], annee_scolaire=row["annee_scolaire_annee"]),
            id=row["id"]
        )

    def get_all(self) -> List[GroupeScolaire]:
        with self.db.get_connection() as con:
            with con.cursor(dictionary=True) as cursor:
                cursor.execute("""
                    SELECT gs.*, 
                        n.id as niveau_id, n.niveau as niveau_nom,
                        f.id as filiere_id, f.libelle as filiere_nom,
                        s.id as section_id, s.section as section_nom,           
                        g.id as groupe_id, g.groupe as groupe_nom,
                        a.id as annee_scolaire_id, a.annee_scolaire as annee_scolaire_annee

                    FROM GroupeScolaires gs
                    JOIN Niveaux n ON gs.niveau_id = n.id
                    JOIN Filieres f ON gs.filiere_id = f.id
                    JOIN Sections s ON gs.section_id = s.id
                    JOIN Groupes g ON gs.groupe_id = g.id
                    JOIN AnneesScolaires a ON gs.annee_scolaire_id = a.id
                """)
                rows = cursor.fetchall()
        
        if not rows:
            return []
        
        resultat = []
        for row in rows:
            niveau = Niveau(id=row["niveau_id"], niveau=row["niveau_nom"])
            filiere = Filiere(id=row["filiere_id"], libelle=row["filiere_nom"])
            section = Section(id=row["section_id"], section=row["section_nom"])
            groupe = Groupe(id=row["groupe_id"], groupe=row["groupe_nom"])
            annee = Annee_Scolaire(id=row["annee_scolaire_id"], annee_scolaire=row["annee_scolaire_annee"])
            resultat.append(GroupeScolaire(
                niveau=niveau,
                filiere=filiere,
                section=section,
                groupe=groupe,
                annee_scolaire=annee,
                id=row["id"]
            ))
        return resultat

    def update(self, groupe_scolaire: GroupeScolaire) -> GroupeScolaire | None:

        with self.db.get_connection() as con:
            with con.cursor() as cursor:
                cursor.execute(
                    """
                    UPDATE GroupeScolaires
                    SET niveau_id = %s,
                        filiere_id = %s,
                        section_id = %s,
                        groupe_id = %s,
                        annee_scolaire_id = %s
                    WHERE id = %s
                    """,
                    (
                        groupe_scolaire.niveau.id,
                        groupe_scolaire.filiere.id,
                        groupe_scolaire.section.id,
                        groupe_scolaire.groupe.id,
                        groupe_scolaire.annee_scolaire.id,
                        groupe_scolaire.id
                    )
                )
                con.commit()

        return self.get_by_id(groupe_scolaire.id)

    def delete(self, entity_id: int) -> bool:
        with self.db.get_connection() as con:
            with con.cursor() as cursor:
                cursor.execute(
                    "DELETE FROM GroupeScolaires WHERE id = %s",
                    (entity_id,)
                )
                con.commit()
                rowcount = cursor.rowcount
        
        return rowcount > 0


