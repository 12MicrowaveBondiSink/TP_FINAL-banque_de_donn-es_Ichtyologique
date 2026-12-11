import sqlite3
DB_PATH = "Donnees.db"

class Sqlite:
    def __init__(self):
        self.conn = sqlite3.connect(DB_PATH)
    def creer_employee(self, mot_passe, prenom, nom, date_naissance):
        cursor = self.conn.cursor()
        cursor.execute("""
                    CREATE TABLE IF NOT EXISTS employees (
                        id INTEGER PRIMARY KEY AUTOINCREMENT,
                        mot_passe TEXT NOT NULL,
                        prenom TEXT NOT NULL,
                        nom TEXT NOT NULL,
                        date_naissance TEXT NOT NULL
                    )
                """)
        self.conn.commit()
        cursor.execute("INSERT INTO employees (mot_passe, prenom, nom, date_naissance) VALUES (?, ?, ?, ?)",
                          (mot_passe, prenom, nom, date_naissance)
                          )
        self.conn.commit()

    def _fetch_employee(self, id, mot_passe):
        cursor = self.conn.cursor()
        cursor.execute(f"Select id FROM employees WHERE mot_passe = {mot_passe} AND id = {id}")
        return cursor.fetchone()
    def ajouter_poisson(self, poisson):
        cursor = self.conn.cursor()
        cursor.execute("""
                            CREATE TABLE IF NOT EXISTS poissons (
                                id INTEGER PRIMARY KEY AUTOINCREMENT,
                                espece TEXT NOT NULL,
                                poids TEXT NOT NULL,
                                taille TEXT NOT NULL,
                                latitude TEXT NOT NULL,
                                longitude  TEXT NOT NULL,
                                sexe TEXT NOT NULL,
                                sante BOOL NOT NULL,
                                niveau_sante TEXT NOT NULL
                            )
                        """)
        self.conn.commit()
        cursor.execute("INSERT INTO poissons (espece, poids, taille, latitude, longitude, sexe, sante, niveau_sante)"
                          " VALUES (?, ?, ?, ?, ?, ?, ?, ?)",
                          (poisson.espece, poisson.poids, poisson.taille, poisson.latitude, poisson.longitude,
                           poisson.sexe, poisson.sante, poisson.niveau_sante)
                          )
        self.conn.commit()
        id = cursor.lastrowid
        return id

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
    def rechercher_poisson(self, id_poisson):
        cursor = self.conn.cursor()
        cursor.execute("""
        SELECT id
        FROM poissons
        WHERE id = ?
        """, (id_poisson,))
        resultat = cursor.fetchone()
        return resultat is not None
    def fetch_poissons(self):
        cursor = self.conn.cursor()

        cursor.execute("""
                            SELECT *
                            FROM poissons
                            ORDER BY id DESC
                        """)

        lignes = cursor.fetchall()
        return lignes

    def ajouter_recherche(self, recherche):
        cursor = self.conn.cursor()
        cursor.execute("""
                                    CREATE TABLE IF NOT EXISTS recherches (
                                        id INTEGER PRIMARY KEY AUTOINCREMENT,
                                        id_poissons TEXT NOT NULL,
                                        date TEXT NOT NULL,
                                        profondeur TEXT NOT NULL,
                                        latitude TEXT NOT NULL,
                                        longitude  TEXT NOT NULL,
                                        superficie TEXT NOT NULL
                                    
                                    )
                                """)
        self.conn.commit()
        cursor.execute("INSERT INTO recherches (id_poissons, date, profondeur, latitude, longitude, superficie)"
                       " VALUES (?, ?, ?, ?, ?, ?)",
                       (recherche.id_poissons, recherche.date, recherche.profondeur, recherche.latitude, recherche.longitude,recherche.superficie)
                       )
        self.conn.commit()
        id = cursor.lastrowid
        return id
    def fetch_recherches(self):
        cursor = self.conn.cursor()

        cursor.execute("""
                                   SELECT *
                                   FROM recherches
                                   ORDER BY id DESC
                               """)

        lignes = cursor.fetchall()
        return lignes