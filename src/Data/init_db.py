from Data.Database import Database
TABLES = [
    """CREATE TABLE IF NOT EXISTS Departements (
        id INT AUTO_INCREMENT PRIMARY KEY,
        nom VARCHAR(50) NOT NULL UNIQUE
    );""",
    """CREATE TABLE IF NOT EXISTS Specialites (
        id INT AUTO_INCREMENT PRIMARY KEY,
        specialite VARCHAR(50) NOT NULL UNIQUE
    );""",
    """CREATE TABLE IF NOT EXISTS Filieres (
        id INT AUTO_INCREMENT PRIMARY KEY,
        libelle VARCHAR(50) NOT NULL UNIQUE
    );""",
    """CREATE TABLE IF NOT EXISTS Niveaux (
        id INT AUTO_INCREMENT PRIMARY KEY,
        niveau ENUM('S1','S2','S3','S4','S5','S6','Master1','Master2','Doctorat','Post-Doctorat') NOT NULL UNIQUE
    );""",
    """CREATE TABLE IF NOT EXISTS AnneesScolaires (
        id INT AUTO_INCREMENT PRIMARY KEY,
        annee_scolaire VARCHAR(9) NOT NULL UNIQUE
    );""",
    """CREATE TABLE IF NOT EXISTS Groupes (
        id INT AUTO_INCREMENT PRIMARY KEY,
        groupe VARCHAR(1) NOT NULL UNIQUE
    );""",
    """CREATE TABLE IF NOT EXISTS Sections (
        id INT AUTO_INCREMENT PRIMARY KEY,
        section VARCHAR(1) NOT NULL UNIQUE
    );""",
    """CREATE TABLE IF NOT EXISTS GroupeScolaires (
        id INT AUTO_INCREMENT PRIMARY KEY,
        niveau_id INT NOT NULL,
        filiere_id INT NOT NULL,
        section_id INT NOT NULL,
        groupe_id INT NOT NULL,
        annee_scolaire_id INT NOT NULL,
        FOREIGN KEY (niveau_id) REFERENCES Niveaux(id),
        FOREIGN KEY (filiere_id) REFERENCES Filieres(id),
        FOREIGN KEY (section_id) REFERENCES Sections(id),
        FOREIGN KEY (groupe_id) REFERENCES Groupes(id),
        FOREIGN KEY (annee_scolaire_id) REFERENCES AnneesScolaires(id)
            ON DELETE RESTRICT,
        CONSTRAINT unique_groupe UNIQUE (niveau_id, filiere_id, section_id, groupe_id, annee_scolaire_id)
    );""",
    """CREATE TABLE IF NOT EXISTS Professeurs (
        cin VARCHAR(8) PRIMARY KEY,
        prenom VARCHAR(50) NOT NULL,
        nom VARCHAR(50) NOT NULL,
        date_naissance DATE NOT NULL,
        email VARCHAR(100) NOT NULL UNIQUE,
        phone VARCHAR(20) NOT NULL UNIQUE,
        adresse VARCHAR(200) NOT NULL,
        departement_id int NOT NULL,
        specialite_id int NOT NULL,
        date_embauche DATE NOT NULL,
        FOREIGN KEY (departement_id) REFERENCES Departements(id),
        FOREIGN KEY (specialite_id) REFERENCES Specialites(id)
            ON DELETE RESTRICT
    );""",
    """CREATE TABLE IF NOT EXISTS Polycopes (
        id INT AUTO_INCREMENT PRIMARY KEY,
        titre VARCHAR(200) NOT NULL,
        fichier_pdf VARCHAR(200) NOT NULL,
        sommaire VARCHAR(250),
        niveau_id INT NOT NULL,
        filiere_id INT NOT NULL,
        cin_professeur VARCHAR(8),
        FOREIGN KEY (niveau_id) REFERENCES Niveaux(id),
        FOREIGN KEY (filiere_id) REFERENCES Filieres(id),
        FOREIGN KEY (cin_professeur) REFERENCES Professeurs(cin)
            ON DELETE RESTRICT
    );""",
    """CREATE TABLE IF NOT EXISTS Salles (
        id INT AUTO_INCREMENT PRIMARY KEY,
        N_salle INT NOT NULL UNIQUE,
        departement_id int NOT NULL,
        FOREIGN KEY (departement_id) REFERENCES Departements(id)
            ON DELETE RESTRICT
    );""",
    """CREATE TABLE IF NOT EXISTS Cours (
        id INT AUTO_INCREMENT PRIMARY KEY,
        matiere VARCHAR(100) NOT NULL,
        date_cours DATE NOT NULL,
        duree VARCHAR(5) NOT NULL,
        groupe_scolaire_id INT NOT NULL,
        cin_professeur VARCHAR(8) NOT NULL,
        id_polycope INT NOT NULL,
        id_salle INT NOT NULL,
        FOREIGN KEY (groupe_scolaire_id) REFERENCES GroupeScolaires(id),
        FOREIGN KEY (cin_professeur) REFERENCES Professeurs(cin),
        FOREIGN KEY (id_polycope) REFERENCES Polycopes(id),
        FOREIGN KEY (id_salle) REFERENCES Salles(id)
            ON DELETE RESTRICT,
        CONSTRAINT unique_cours UNIQUE (date_cours, groupe_scolaire_id, id_salle, cin_professeur)
    );""",
    """CREATE TABLE IF NOT EXISTS Etudiants (
        cin VARCHAR(8) PRIMARY KEY NOT NULL UNIQUE,
        prenom VARCHAR(50) NOT NULL,
        nom VARCHAR(50) NOT NULL,
        date_naissance DATE NOT NULL,
        email VARCHAR(100) NOT NULL UNIQUE,
        phone VARCHAR(20) NOT NULL UNIQUE,
        adresse VARCHAR(200) NOT NULL,
        niveau_id INT NOT NULL,
        filiere_id INT NOT NULL,
        groupe_scolaire_id INT NOT NULL,
        FOREIGN KEY (niveau_id) REFERENCES Niveaux(id),
        FOREIGN KEY (filiere_id) REFERENCES Filieres(id),
        FOREIGN KEY (groupe_scolaire_id) REFERENCES GroupeScolaires(id)
            ON DELETE RESTRICT
    );""",
    """DELIMITER $$

    CREATE TRIGGER before_insert_etudiant
    BEFORE INSERT ON Etudiants
    FOR EACH ROW
    BEGIN
        DECLARE total INT;
        
        SELECT COUNT(*) INTO total
        FROM Etudiants
        WHERE groupe_scolaire_id = NEW.groupe_scolaire_id;
        
        IF total >= 100 THEN
            SIGNAL SQLSTATE '45000'
            SET MESSAGE_TEXT = 'Ce groupe scolaire est complet (100 étudiants max)';
        END IF;
    END$$

    DELIMITER ;"""
]
import re
def init_db() -> None:
    try:
        db=Database()
        db.create_database()
        con = db.get_connection()
        with con.cursor() as mycursor:
            mycursor.execute(f"USE {db.db_name}")
            mycursor.execute("SHOW TABLES")
            tables = [table[0] for table in mycursor.fetchall()]
            for table_sql in TABLES:
                match = re.search(r'CREATE TABLE IF NOT EXISTS (\w+)', table_sql)
                if match:
                    table_name = match.group(1).lower()
                    if table_name not in tables:
                        mycursor.execute(table_sql)
                        print(f"Table créée avec succès: {table_name}")
        con.commit()
        mycursor.close()
        con.close()
    except Exception as e:
        raise RuntimeError(f"Erreur lors de l'initialisation de la base de données: {e}")


