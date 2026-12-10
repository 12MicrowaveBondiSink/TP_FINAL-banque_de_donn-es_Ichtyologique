import tkinter as tk
from tkinter import ttk, messagebox, filedialog, scrolledtext
from classes_donnees import*
from poisson import *
from Gestion_SQLite import *
from Recherches import *
from graphique import *
import json, csv

from poisson import Poisson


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
        self.creer_widgets()

    def creer_widgets(self):
        self.title("Gestion population de poissons")
        self.geometry("900x900")

        self.rowconfigure([0,1,2,3], weight=1)
        self.columnconfigure(0, weight=1)

        tk.Label(self, text = "Bienvenue dans la base de donnée de la population de poisson", font = ("Arial", 18, "bold")).grid(row=0, column=0, sticky="ew", padx=10, pady=10)
        tk.Button(self, text = "Ajouter un individu à la base de donnée", command= self.ajouter_poisson, font = ("Arial", 20, "bold")).grid(row=1, column=0, sticky="nsew", padx=20, pady=20)
        tk.Button(self, text = "Ajouter une recherche à la base de donnée", command= self.ajouter_recherche, font = ("Arial", 20, "bold")).grid(row=2, column=0, sticky="nsew", padx=20, pady=20)
        tk.Button(self, text = "Mesure des données et estimation de la population courante ou future", command= self.voir_graphiques, font = ("Arial", 20, "bold")).grid(row=3, column=0, sticky="nsew", padx=20, pady=20)

    def ajouter_poisson(self):
        # Appelle la classe poisson qui ajoute un poisson ou non
        self.poisson_sous_app.creer_widgets()

    def ajouter_recherche(self):
        self.recherche_sous_app.creer_widgets()


    def voir_graphiques(self):
        self.graphique_sous_app.creer_widgets()






if __name__ == "__main__":
    app = Interface()
    app.mainloop()