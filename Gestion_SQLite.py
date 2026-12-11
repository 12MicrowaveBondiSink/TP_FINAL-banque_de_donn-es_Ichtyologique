import sqlite3

from matplotlib.units import DecimalConverter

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
    def modifier_poisson(self, poisson, id):
        cursor = self.conn.cursor()
        cursor.execute("""UPDATE poissons 
                       SET espece = ?, poids = ?, taille = ?, latitude = ?, longitude= ?, sexe = ?, sante = ?, niveau_sante = ?
                       WHERE id = ?"""
                     ,
                       (poisson.espece, poisson.poids, poisson.taille, poisson.latitude, poisson.longitude,
                        poisson.sexe, poisson.sante, poisson.niveau_sante, id)
                       )
        self.conn.commit()
    def supprimer_poisson(self, id):
        cursor = self.conn.cursor()
        cursor.execute("""DELETE FROM poissons WHERE id = ?""", (id,))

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
                                        profondeur INT NOT NULL,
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
    def fetch_id_poissons_recherches(self, profondeur):
        cursor = self.conn.cursor()

        cursor.execute("""
                                           SELECT id_poissons
                                           FROM recherches
                                           WHERE profondeur < ? and profondeur > ?
                                           ORDER BY id DESC
                                       """, (profondeur[1], profondeur[0]))

        lignes = cursor.fetchall()
        # Fait avec l'IA. J'ai essayé seul pendant 1 heure.
        resultat = [int(x.strip().strip("'\"")) for s in lignes for x in s[0].strip("[]").split(",") if x.strip()]

        return resultat
    def rechercher_especes(self):
        cursor = self.conn.cursor()
        cursor.execute("""
        SELECT espece
        FROM poissons
        GROUP BY espece""")
        especes = cursor.fetchall()
        return especes
    def retourner_coordonnees(self, espece, sante, profondeur):
        cursor = self.conn.cursor()

        conditions = []
        parametres = []

        if espece != "Tous":
            conditions.append("espece = ?")
            parametres.append(espece)

        if sante != "Peu importe":
            conditions.append("sante = ?")
            parametres.append(sante)

        if profondeur:
            id_poissons = self.fetch_id_poissons_recherches(profondeur)
            if not id_poissons:
                return []  # aucun poisson ne correspond à cette profondeur
            placeholders = ", ".join("?" * len(id_poissons))
            conditions.append(f"id IN ({placeholders})")
            parametres.extend(id_poissons)

        requete = "SELECT latitude, longitude FROM poissons"
        if conditions:
            requete += " WHERE " + " AND ".join(conditions)

        cursor.execute(requete, parametres)
        points = cursor.fetchall()
        vraies_points = [(point[0].strip("[]'\" "), point[1].strip("[]'\" ")) for point in points]
        return vraies_points