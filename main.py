import tkinter as tk
from tkinter import ttk, messagebox, filedialog, scrolledtext
from recherches import Recherches
from graphique import Graphique
import sqlite3
from Gestion_SQLite import Sqlite
from classes_donnees import DonneePoisson, DonneeRecherche
import random
from constante import *
from global_land_mask import globe
from poisson import Poisson
from fichier import Fichier

class Interface(tk.Tk):
    def __init__(self):
        super().__init__()
        self.db = Sqlite()
        self.db.creer_employee("1234","Admin", "Charbonneau", "2026/11/24")
        self.login()


    def login(self):
        self.login_win = tk.Toplevel(self)
        self.login_win.title("Login")
        self.login_win.geometry("400x200")
        self.login_win.columnconfigure(0, weight=1)
        self.login_win.columnconfigure(1, weight=3)
        self.login_win.rowconfigure([0,1,2,3], weight=1)
        tk.Label(self.login_win, text="Veuillez vous connecter" ,font = ("Arial", 16, "bold")).grid(row=0, column=0, columnspan=2, sticky="ew", padx=10, pady=10)
        tk.Label(self.login_win, text="Numéro d'utilisateur : ").grid(row=1, column=0, sticky="w", padx=10, pady=10)
        tk.Label(self.login_win, text="Mot de passe : ").grid(row=2, column=0, sticky="w", padx=10, pady=10)
        self.entry_id = tk.Entry(self.login_win)
        self.entry_mot_pase = tk.Entry(self.login_win)
        self.entry_id.grid(row=1, column=1, sticky="ew", padx=10, pady=10)
        self.entry_mot_pase.grid(row=2, column=1, sticky = "ew", padx=10, pady=10)
        tk.Button(self.login_win, text="Confirmer", command= self.confirmer_login).grid(row=3, column=0, columnspan=2, sticky="ew", padx=10, pady=10)


    def confirmer_login(self):
        id = self.entry_id.get().strip()
        mot_passe = self.entry_mot_pase.get().strip()
        if not id or not mot_passe or not self.db._fetch_employee(id, mot_passe):
            messagebox.showerror("Erreur", "Veuillez entrer un numéro d'utilisateur et un mot de passe valide")
            self.entry_id.delete(0, tk.END)
            self.entry_mot_pase.delete(0, tk.END)
            return
        self.login_win.destroy()
        self.recherche = False
        self.poisson_sous_app = Poisson(self.db)
        self.recherche_sous_app = Recherches(self.db)
        self.graphique_sous_app = Graphique(self.db)
        self.fichier_sous_app = Fichier(self.db)
        self.creer_widgets()

    def creer_widgets(self):
        self.title("Gestion population de poissons")
        self.geometry("900x900")

        self.rowconfigure([0,1,2,3,4,5], weight=1)
        self.columnconfigure(0, weight=1)

        tk.Label(self, text = "Bienvenue dans la base de donnée de la population de poisson", font = ("Arial", 18, "bold")).grid(row=0, column=0, sticky="ew", padx=10, pady=10)
        tk.Button(self, text = "Ajouter un individu à la base de donnée", command= self.ajouter_poisson, font = ("Arial", 12, "bold")).grid(row=1, column=0, sticky="nsew", padx=20, pady=20)
        tk.Button(self, text = "Ajouter une recherche à la base de donnée", command= self.ajouter_recherche, font = ("Arial", 12, "bold")).grid(row=2, column=0, sticky="nsew", padx=20, pady=20)
        tk.Button(self, text = "Mesure des données et estimation de la population courante ou future", command= self.voir_graphiques, font = ("Arial", 12, "bold")).grid(row=3, column=0, sticky="nsew", padx=20, pady=20)
        tk.Button(self, text="Importer ou exporter", command=self.importer_exporter,
                  font=("Arial", 12, "bold")).grid(row=4, column=0, sticky="nsew", padx=20, pady=20)

        tk.Button(self, text = "Ajouter les tests aléatoires automatisés", command = self.ajouter_tests, font = ("Arial", 12, "bold")).grid(row=5, column=0, sticky="nsew", padx=20, pady=20)

    def ajouter_poisson(self):
        # Appelle la classe poisson qui ajoute un poisson ou non
        self.poisson_sous_app.creer_widgets()

    def ajouter_recherche(self):
        self.recherche_sous_app.creer_widgets()


    def voir_graphiques(self):
        self.graphique_sous_app.creer_widgets()

    def importer_exporter(self):
        self.fichier_sous_app.creer_widgets()

    def ajouter_tests(self):
        # Génère 50 poissons dans l'océan
        nb_poissons = 50
        nb_poissons_par_recherche = 10
        recherches = int(nb_poissons/nb_poissons_par_recherche)
        for _ in range(nb_poissons):
            poids = round(random.uniform(0.0, 35.0), 2)
            taille = round(random.uniform(10.0, 110.0), 2)
            index_sexe = random.randint(0, 2)
            sexe = SEXE[index_sexe]
            index_sante = random.randint(0, 1)
            sante = [True, False][index_sante]
            while True:
                latitude = round(random.uniform(-90, 90), 2)
                longitude = round(random.uniform(-180, 180), 2)
                if globe.is_ocean(latitude, longitude):
                    break
            poisson = DonneePoisson("Katsuwonus pelamis", poids, taille, [str(latitude)], [str(longitude)], sexe, sante, "blablabla")
            self.db.ajouter_poisson(poisson)
        for index_id in range(recherches):
            id_poissons = [str(index_id * nb_poissons_par_recherche + i) for i in range(1, nb_poissons_par_recherche + 1)]
            date = "2026/12/10"
            profondeur = str(round(random.uniform(0.0, 5000), 2))
            superficie = 0
            while True:
                latitude = round(random.uniform(-90, 90), 2)
                longitude = round(random.uniform(-180, 180), 2)
                if globe.is_ocean(latitude, longitude):
                    break
            print(id_poissons)
            recherche = DonneeRecherche(self.db, id_poissons, date, profondeur, latitude, longitude, superficie)
            self.db.ajouter_recherche(recherche)
        messagebox.showinfo("Succès", "Les tests automatisés ont été entrés avec succès")






if __name__ == "__main__":
    app = Interface()
    app.mainloop()