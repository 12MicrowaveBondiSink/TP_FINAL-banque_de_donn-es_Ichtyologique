import csv, json
from tkinter import filedialog, messagebox
from constante import DONNEES_POISSON
from classes_donnees import DonneePoisson, DonneeRecherche
import tkinter as tk
from Gestion_SQLite import *
# classe qui sert pour l'importation ou l'exportation d'un fichier
class Fichier(tk.Tk):
    def __init__(self, db):
        # Initialisation de tkinter et de l'interface
        super().__init__()
        self.db = db
    def creer_widgets(self):
        """cree la widget de la fichier"""
        self.deiconify()
        self.title("menu données fichier")
        self.geometry("700x400")
        self.columnconfigure(0, weight=1)
        self.rowconfigure([0,1,2,3,4], weight=1)
        tk.Button(self, text="Importer JSON", command=lambda:self.importer_Json()).grid(row=0, column=0, sticky="nsew")
        tk.Button(self, text="Importer CSV", command=lambda:self.importer_CSV()).grid(row=1, column=0, sticky="nsew")
        tk.Button(self, text="Exporter JSON", command=lambda:self.exporter_Json(self.donnees())).grid(row=2, column=0, sticky="nsew")
        tk.Button(self, text="Exporter CSV", command=lambda:self.exporter_CSV(self.donnees())).grid(row=3, column=0, sticky="nsew")
        tk.Button(self, text="Quitter", command=lambda:self.withdraw()).grid(row=4, column=0, sticky="nsew")

    def importer_Json(self):
        """importe un fichier Json
        retourne le fichier CSV en liste"""
        path = filedialog.askopenfilename(filetypes=[("JSON", "*.json")])
        if not path:
            return
        try:
            with open(path, "r", encoding="utf-8") as f:
                data = json.load(f)
                nouvelles_lignes = []
                for poisson in data[0]:
                    espece = poisson['espece']
                    poids = poisson['poids']
                    taille = poisson['taille']
                    latitude = poisson['latitude']
                    latitude_liste = [x.strip().strip("'\"") for x in latitude.strip("[]").split(",")]
                    longitude = poisson['longitude']
                    longitude_liste = [x.strip().strip("'\"") for x in longitude.strip("[]").split(",")]
                    sexe = poisson['sexe']
                    sante = True if poisson['sante'] == 1 else False
                    poisson = DonneePoisson(espece, poids, taille, latitude_liste, longitude_liste, sexe, sante, "blablabla")
                    self.db.ajouter_poisson(poisson)
                for recherche in data[1]:
                    id_poissons = recherche['id_poissons']
                    id_poissons_liste = [x.strip().strip("'\"") for x in id_poissons.strip("[]").split(",")]
                    date = recherche["date"]
                    profondeur = recherche["profondeur"]
                    latitude_r = recherche["latitude"]
                    longitude_r = recherche["longitude"]
                    superficie = recherche["superficie"]

                    recherche = DonneeRecherche(self.db, id_poissons_liste, date, profondeur, latitude_r, longitude_r, superficie)
                    self.db.ajouter_recherche(recherche)
                messagebox.showinfo("Succès", "Infos ajouter avec succès!")

        except Exception as e:
            messagebox.showerror("Échec import", str(e))
            return

    def importer_CSV(self):
        """importe un fichier CSV
        retourne le fichier CSV en liste"""
        path = filedialog.askopenfilename(filetypes=[("CSV", "*.csv")])
        if not path:
            return
        try:
            with open(path, mode="r", encoding="utf-8") as f:
                reader = csv.DictReader(f)
                lit_poisson = True
                for row in reader:
                    print(row)
                    if row['id'] == "id_poissons":
                        lit_poisson = False
                        continue
                    if lit_poisson:
                        print("poisson")
                        espece = row['espece']
                        poids = row['poids']
                        taille = row['taille']
                        latitude = row['latitude']
                        latitude_liste = [x.strip().strip("'\"") for x in latitude.strip("[]").split(",")]
                        longitude = row['longitude']
                        longitude_liste = [x.strip().strip("'\"") for x in longitude.strip("[]").split(",")]
                        sexe = row['sexe']
                        sante = True if row['sante'] == 1 else False
                        poisson = DonneePoisson(espece, poids, taille, latitude_liste, longitude_liste, sexe, sante,
                                                "blablabla")
                        self.db.ajouter_poisson(poisson)
                        continue
                    id_poissons = row['espece']
                    id_poissons_liste = [x.strip().strip("'\"") for x in id_poissons.strip("[]").split(",")]
                    date = row["poids"]
                    profondeur = row["taille"]
                    latitude_r = row["latitude"]
                    longitude_r = row["longitude"]
                    superficie = row["sexe"]

                    recherche = DonneeRecherche(self.db, id_poissons_liste, date, profondeur, latitude_r, longitude_r,
                                                superficie)
                    self.db.ajouter_recherche(recherche)


                messagebox.showinfo("Succès", "Info ajouter avec succès")


        except Exception as e:
            messagebox.showerror("Échec import", str(e))
            return

    def exporter_Json(self, data):
        """exporte un fichier Json
        recoit un liste contenant un dict de chaque poisson et recherche"""
        path = filedialog.asksaveasfilename(defaultextension=".json", filetypes=[("JSON", "*.json")])
        if not path:
            return
        try:
            data_finale = [[],[]]
            with open(path, mode="w", encoding="utf-8", newline="") as f:
                for poisson in data[0]:
                    data_finale[0].append({"id" : poisson[0],"espece": poisson[1], "poids": poisson[2], "taille": poisson[3],
                                        "latitude": poisson[4], "longitude": poisson[5], "sexe": poisson[6], "sante": poisson[7]})
                for recherche in data[1]:
                    data_finale[1].append({"id" : recherche[0], "id_poissons": recherche[1], "date": recherche[2],
                                           "profondeur": recherche[3], "latitude": recherche[4], "longitude": recherche[5], "superficie": recherche[6]})
                json.dump(data_finale, f, indent=4)
            messagebox.showinfo("Export Json", "Export terminé")
        except Exception as e:
            messagebox.showerror("Échec export", str(e))

    def exporter_CSV(self, data):
        """exporte un fichier CSV
        recoit un liste contenant un dict de chaque poisson"""
        path = filedialog.asksaveasfilename(defaultextension=".csv", filetypes=[("CSV", "*.csv")])
        if not path:
            return
        try:
            with open(path, mode="w", encoding="utf-8", newline="") as f:
                writer = csv.writer(f)
                writer.writerow(("id", "espece", "poids", "taille", "latitude", "longitude", "sexe", "sante", "niveau_sante"))
                for row in data[0]:
                    writer.writerow(row)
                writer.writerow(("id_poissons", "date", "profondeur", "latitude", "longitude", "superficie"))
                for row in data[1]:
                    writer.writerow(row)
                messagebox.showinfo("Export CSV", "Export terminé")
        except Exception as e:
            messagebox.showerror("Échec export", str(e))
    def donnees(self):
        print("y")
        poissons = self.db.fetch_poissons()
        recherches = self.db.fetch_recherches()
        print(recherches)
        print(poissons)
        return [poissons, recherches]