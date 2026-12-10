import csv, json
from tkinter import filedialog, messagebox
from constante import DONNEES_POISSON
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
        self.rowconfigure([0,1,2,3], weight=1)
        tk.Button(self, text="Importer JSON", command=lambda:self.importer_Json).grid(row=0, column=0, sticky="nsew")
        tk.Button(self, text="Importer CSV", command=lambda:self.importer_CSV()).grid(row=0, column=0, sticky="nsew")
        tk.Button(self, text="Exporter JSON", command=lambda:self.exporter_Json(self.donnees)).grid(row=0, column=0, sticky="nsew")
        tk.Button(self, text="Exporter CSV", command=lambda:self.exporter_CSV(self.donnees)).grid(row=0, column=0, sticky="nsew")

    def importer_Json(self):
        """importe un fichier Json
        retourne le fichier CSV en liste"""
        path = filedialog.askopenfilename(title="Importer JSON", filetypes=(("JSON", "*.json"), ("All files")))
        if not path:
            return
        try:
            with open(path, "r", encoding="utf-8") as f:
                data = json.load(f)
                nouvelles_lignes = []
                for r in data:
                    if isinstance(r, dict):
                        ligne = {}
                        for k in DONNEES_POISSON:
                            ligne[k] = r.get(k)
                        nouvelles_lignes.append(ligne)
                return nouvelles_lignes
        except Exception as e:
            messagebox.showerror("Échec import", str(e))
            return

    def importer_CSV(self):
        """importe un fichier CSV
        retourne le fichier CSV en liste"""
        path = filedialog.askopenfilename(title="Importer CSV", filetypes=("CSV", "*.csv"))
        if not path:
            return
        try:
            with open(path, "r", encoding="utf-8") as f:
                reader = csv.DictReader(f)
                nouvelles_lignes = []
                for r in reader:
                    ligne = {}
                    for k in DONNEES_POISSON:
                        ligne[k] = r.get(k)
                    nouvelles_lignes.append(ligne)
                return nouvelles_lignes
        except Exception as e:
            messagebox.showerror("Échec import", str(e))
            return

    def exporter_Json(self, data):
        """exporte un fichier Json
        recoit un liste contenant un dict de chaque poisson"""
        path = filedialog.asksaveasfilename(title="Exporter Json", defaultextension=".json",
                                            filetypes=[("Json files", "*.json")])
        if not path:
            return
        try:
            with open(path, "w", encoding="utf-8") as f:
                json.dump(data, f, indent=4)
            messagebox.showinfo("Export Json", "Export terminé")
        except Exception as e:
            messagebox.showerror("Échec export", str(e))

    def exporter_CSV(self, data):
        """exporte un fichier CSV
        recoit un liste contenant un dict de chaque poisson"""
        path = filedialog.asksaveasfilename(title = "Export CSV", defaultextension=".csv",
                                            filestypes=[("CSV files", "*.csv")])
        if not path:
            return
        try:
            with open(path, "w", encoding="utf-8", newline="") as f:
                writer = csv.DictWriter(f, fieldnames=["id", "espece", "poids", "taille", "latitude", "longitude", "sexe", "sante", "niveau_sante"])
                print(data[0])
                print(data[1])
                for row in data[0]:
                    ligne = {}
                    for k in DONNEES_POISSON:
                        ligne[k] = row.get(k, "")
                    writer.writenow(ligne)
                messagebox.showinfo("Export CSV", "Export terminé")
        except Exception as e:
            messagebox.showerror("Échec export", str(e))
    def donnees(self):
        return[self.db.fetch_poissons, self.db.fetch_recherches]