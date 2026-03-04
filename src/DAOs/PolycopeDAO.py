from pathlib import Path

from DAOs.BaseRepository import BaseRepository

from Data.Database import Database
from Models.Departement import Departement
from Models.Filiere import Filiere
from Models.Niveau import Niveau
from Models.Polycope import Polycope
from typing import List

from Models.Professeur import Professeur
from Models.Specialite import Specialite

class PolycopeDAO(BaseRepository[Polycope]):

    def __init__(self):
        self.db = Database()

    def add(self, polycope: Polycope) -> Polycope:
        with self.db.get_connection() as con:
            with con.cursor() as cursor:
                cursor.execute(
                    "INSERT INTO Polycopes (titre, fichier_pdf, sommaire, niveau_id, filiere_id, cin_professeur) VALUES (%s, %s, %s, %s, %s, %s)",
                    (polycope.titre, str(polycope.fichier_pdf), polycope.sommaire, polycope.niveau.id, polycope.filiere.id, polycope.ecrivain.cin)
                )
                con.commit()
                polycope.id = cursor.lastrowid

        return polycope

    def get_by_id(self, entity_id: int) -> Polycope | None:
        with self.db.get_connection() as con:
            with con.cursor(dictionary=True) as cursor:
                cursor.execute("""
                    SELECT p.*, 
                        n.id as niveau_id, n.niveau as niveau_nom,
                        f.id as filiere_id, f.libelle as filiere_nom,

                        pr.cin as professeur_cin,
                        pr.prenom as professeur_prenom,
                        pr.nom as professeur_nom,
                        pr.date_naissance as professeur_date_naissance,
                        pr.email as professeur_email,
                        pr.phone as professeur_phone,
                        pr.adresse as professeur_adresse,
                        pr.date_embauche as professeur_date_embauche,

                        d.id as departement_id,
                        d.nom as departement_nom,

                        s.id as specialite_id,
                        s.specialite as specialite_nom

                    FROM Polycopes p
                    JOIN Niveaux n ON p.niveau_id = n.id
                    JOIN Filieres f ON p.filiere_id = f.id
                    JOIN Professeurs pr ON p.cin_professeur = pr.cin
                    JOIN Departements d ON pr.departement_id = d.id
                    JOIN Specialites s ON pr.specialite_id = s.id
                    WHERE p.id = %s
                """, (entity_id,))
                row = cursor.fetchone()

        if row is None:
            return None
        
        return Polycope(
            titre=row["titre"],
            fichier_pdf=Path(row["fichier_pdf"]),
            sommaire=row["sommaire"],
            niveau=Niveau(id=row["niveau_id"], niveau=row["niveau_nom"]),
            filiere=Filiere(id=row["filiere_id"], libelle=row["filiere_nom"]),
            ecrivain=Professeur(
                cin=row["professeur_cin"],
                prenom=row["professeur_prenom"],
                nom=row["professeur_nom"],
                date_naissance=str(row["professeur_date_naissance"]),
                email=row["professeur_email"],
                telephone=row["professeur_phone"],
                adresse=row["professeur_adresse"],
                departement=Departement(id=row["departement_id"], nom=row["departement_nom"]),
                specialite=Specialite(id=row["specialite_id"], specialite=row["specialite_nom"]),
                date_embauche=str(row["professeur_date_embauche"])
            ),
            id=row["id"]
        )

    def get_all(self) -> List[Polycope]:
        with self.db.get_connection() as con:
            with con.cursor(dictionary=True) as cursor:
                cursor.execute("""
                    SELECT p.*, 
                        n.id as niveau_id, n.niveau as niveau_nom,
                        f.id as filiere_id, f.libelle as filiere_nom,

                        pr.cin as professeur_cin,
                        pr.prenom as professeur_prenom,
                        pr.nom as professeur_nom,
                        pr.date_naissance as professeur_date_naissance,
                        pr.email as professeur_email,
                        pr.phone as professeur_phone,
                        pr.adresse as professeur_adresse,
                        pr.date_embauche as professeur_date_embauche,

                        d.id as departement_id,
                        d.nom as departement_nom,

                        s.id as specialite_id,
                        s.specialite as specialite_nom

                    FROM Polycopes p
                    JOIN Niveaux n ON p.niveau_id = n.id
                    JOIN Filieres f ON p.filiere_id = f.id
                    JOIN Professeurs pr ON p.cin_professeur = pr.cin
                    JOIN Departements d ON pr.departement_id = d.id
                    JOIN Specialites s ON pr.specialite_id = s.id
                """)
                rows = cursor.fetchall()

        if not rows:
            return []
        
        resultat = []
        for row in rows:
            resultat.append(Polycope(
                titre=row["titre"],
                fichier_pdf=Path(row["fichier_pdf"]),
                sommaire=row["sommaire"],
                niveau=Niveau(id=row["niveau_id"], niveau=row["niveau_nom"]),
                filiere=Filiere(id=row["filiere_id"], libelle=row["filiere_nom"]),
                ecrivain=Professeur(
                    cin=row["professeur_cin"],
                    prenom=row["professeur_prenom"],
                    nom=row["professeur_nom"],
                    date_naissance=str(row["professeur_date_naissance"]),
                    email=row["professeur_email"],
                    telephone=row["professeur_phone"],
                    adresse=row["professeur_adresse"],
                    departement=Departement(id=row["departement_id"], nom=row["departement_nom"]),
                    specialite=Specialite(id=row["specialite_id"], specialite=row["specialite_nom"]),
                    date_embauche=str(row["professeur_date_embauche"])
                ),
                id=row["id"]
            ))
        
        return resultat

    def update(self, polycope: Polycope) -> Polycope | None:

        with self.db.get_connection() as con:
            with con.cursor() as cursor:
                cursor.execute(
                    """
                    UPDATE Polycopes
                    SET titre = %s,
                        fichier_pdf = %s,
                        sommaire = %s,
                        niveau_id = %s,
                        filiere_id = %s,
                        cin_professeur = %s
                    WHERE id = %s
                    """,
                    (
                        polycope.titre,
                        str(polycope.fichier_pdf),
                        polycope.sommaire,
                        polycope.niveau.id,
                        polycope.filiere.id,
                        polycope.ecrivain.cin,
                        polycope.id
                    )
                )
                con.commit()

        return self.get_by_id(polycope.id)

    def delete(self, entity_id: int) -> bool:
        with self.db.get_connection() as con:
            with con.cursor() as cursor:
                cursor.execute(
                    "DELETE FROM Polycopes WHERE id = %s",
                    (entity_id,)
                )
                con.commit()
                rowcount = cursor.rowcount
                
        return rowcount > 0

