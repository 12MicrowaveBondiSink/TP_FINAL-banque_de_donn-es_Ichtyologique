import sqlite3
DB_PATH = "Donnees.db"

class Sqlite:
    def __init__(self):
        self.conn = sqlite3.connect(DB_PATH)
    def creer_employee(self, mot_passe, prenom, nom, date_naissance):
        self.conn.execute("""
                    CREATE TABLE IF NOT EXISTS employees (
                        id INTEGER PRIMARY KEY AUTOINCREMENT,
                        mot_passe TEXT NOT NULL,
                        prenom TEXT NOT NULL,
                        nom TEXT NOT NULL,
                        date_naissance TEXT NOT NULL
                    )
                """)
        self.conn.commit()
        self.conn.execute("INSERT INTO employees (mot_passe, prenom, nom, date_naissance) VALUES (?, ?, ?, ?)",
                          (mot_passe, prenom, nom, date_naissance)
                          )
        self.conn.commit()

    def _fetch_employee(self, id, mot_passe):
        cursor = self.conn.cursor()
        cursor.execute(f"Select id FROM employees WHERE mot_passe = {mot_passe} AND id = {id}")
        return cursor.fetchone()

    def supprimer_employe(self, prenom, nom, mot_passe):
        curseur = self.conn.execute(
            """
            DELETE FROM employees
            WHERE prenom = ? AND nom = ? AND mot_passe = ?
            """,
            (prenom, nom, mot_passe)
        )
        self.conn.commit()
        return curseur.rowcount