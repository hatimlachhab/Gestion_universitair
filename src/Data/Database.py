import os
from mysql.connector import Error,connect


class Database:
    def __init__(self) -> None:
        try:
            self.db_name = os.getenv("DB_NAME", "gestion_universitaire")
            self.host = os.getenv("DB_HOST","localhost")
            self.user = os.getenv("DB_USER")
            self.password = os.getenv("DB_PASSWORD")
            self.port = int(os.getenv("DB_PORT", "3306"))
        except (TypeError, ValueError) as e:
            print(f"Invalide donnee(s). {e}")

    def create_database(self) -> None:    
        try:
            with connect(
                host = self.host,
                user = self.user,
                password = self.password,
                port = self.port
            ) as con:
                with con.cursor() as mycursor:
                    mycursor.execute(f"CREATE DATABASE IF NOT EXISTS {self.db_name}")
            mycursor.close()
            con.close()
        except Error as e:
            print(f"Erreur lors de creation de la base de données: {e}")     

    def get_connection(self) -> tuple|None:
        try:
            return connect(
                host=self.host,
                user=self.user,
                password=self.password,
                database=self.db_name,
                port=self.port
            )
        except Error as e:
            raise RuntimeError(f"Impossible de se connecter à la base : {e}")

