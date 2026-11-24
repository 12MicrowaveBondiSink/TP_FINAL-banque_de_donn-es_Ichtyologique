import tkinter as tk
from tkinter import ttk, messagebox, filedialog
from classes_donnees import*
from Gestion_SQLite import *
import json, csv


class Interface(tk.Tk):
    def __init__(self):
        super().__init__()
        self.login()
        self.db = Sqlite()
        self.title("Gestion population de poissons")
        self.geometry("900x900")
        self.creer_widgets()

    def creer_widgets(self):
        pass

    def login(self):
        win = tk.Toplevel(self)
        win.title("Login")
        win.geometry("400x400")
        win.columnconfigure(0, weight=1)
        win.columnconfigure(1, weight=3)
        tk.Label(win, text="Veuillez vous connecter" ,font = ("Arial", 16, "bold")).grid(row=0, column=0, columnspan=2, sticky="ew", padx=10, pady=10)
        tk.Label(win, text="Numéro d'utilisateur : ").grid(row=1, column=0, sticky="w", padx=10, pady=10)
        tk.Label(win, text="Mot de passe : ").grid(row=2, column=0, sticky="w", padx=10, pady=10)
        self.entry_num_utilisateur = tk.Entry(win)
        self.entry_mot_pase = tk.Entry(win)
        self.entry_num_utilisateur.grid(row=1, column=1, sticky="ew", padx=10, pady=10)
        self.entry_mot_pase.grid(row=2, column=1, sticky = "ew", padx=10, pady=10)
        tk.Button(win, text="Confirmer", command= lambda: self.confirmer_login()).grid(row=3, column=0, columnspan=2, sticky="ew", padx=10, pady=10)


    def confirmer_login(self):
        pass

if __name__ == "__main__":
    app = Interface()
    app.mainloop()