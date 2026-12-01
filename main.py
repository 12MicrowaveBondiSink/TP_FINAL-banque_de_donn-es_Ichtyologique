import tkinter as tk
from tkinter import ttk, messagebox, filedialog, scrolledtext
from classes_donnees import*
from Gestion_SQLite import *
import json, csv


class Interface(tk.Tk):
    def __init__(self):
        super().__init__()
        self.db = Sqlite()
        self.db.creer_employee("1234","Admin", "Charbonneau", "2026-11-24")
        self.login()


    def login(self):
        self.login_win = tk.Toplevel(self)
        self.login_win.title("Login")
        self.login_win.geometry("400x400")
        self.login_win.columnconfigure(0, weight=1)
        self.login_win.columnconfigure(1, weight=3)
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
        self.creer_widgets()

    def creer_widgets(self):

        self.title("Gestion population de poissons")
        self.geometry("900x900")
        self.rowconfigure(0, weight=1)
        self.columnconfigure(0, weight=1)
        self.frame_menu = tk.Frame(self)

        self.frame_menu.rowconfigure((1,2,3), weight=1)

        self.frame_menu.grid(row=0, column=0, sticky="nsew")

        tk.Label(self.frame_menu, text = "Bienvenue dans la base de donnée de la population de poisson", font = ("Arial", 18, "bold")).grid(row=0, column=0, sticky="ew", padx=10, pady=10)
        tk.Button(self.frame_menu, text = "Ajouter un individu à la base de donnée", command= self.ajouter_poisson, font = ("Arial", 20, "bold")).grid(row=1, column=0, sticky="nsew", padx=20, pady=20)
        tk.Button(self.frame_menu, text = "Ajouter une recherche à la base de donnée", command= self.ajouter_recherche, font = ("Arial", 20, "bold")).grid(row=2, column=0, sticky="nsew", padx=20, pady=20)
        tk.Button(self.frame_menu, text = "Mesure des données et estimation de la population courante ou future", command= self.voir_graphiques, font = ("Arial", 20, "bold")).grid(row=3, column=0, sticky="nsew", padx=20, pady=20)

    def ajouter_poisson(self):
        pass

    def ajouter_recherche(self):
        print("alr")
        self.frame_menu.destroy()
        print("aaaaa")
        self.frame_recherche = tk.Frame(self)
        self.frame_recherche.columnconfigure(0, weight=2)
        self.frame_recherche.columnconfigure(1, weight=3)

        self.frame_recherche.grid(row=0, column=0, sticky="nsew")
        tk.Label(self.frame_recherche, text = "Id de poissons trouvés : ", font=("Arial", 14)).grid(row=0, column=0, sticky="w", padx=5, pady=5)
        tk.Label(self.frame_recherche, text = "Date (AAAA-MM-DD) : ", font=("Arial", 14)).grid(row=1, column=0, sticky="w", padx=5, pady=5)
        tk.Label(self.frame_recherche, text = "Profondeur (m)  : ", font=("Arial", 14)).grid(row=2, column=0, sticky="w", padx=5, pady=5)
        tk.Label(self.frame_recherche, text = "Latitude en degrés : ", font=("Arial", 14)).grid(row=3, column=0, sticky="w", padx=5, pady=5)
        tk.Label(self.frame_recherche, text = "Longitude en degrés : ", font=("Arial", 14)).grid(row=4, column=0, sticky="w", padx=5, pady=5)
        tk.Label(self.frame_recherche, text = "Superficie recherché en km² (optionnelle): ", font=("Arial", 14)).grid(row=5, column=0, sticky="w", padx=5, pady=5)


        tk.Button(self.frame_recherche, text= "Ajouter la recherche à la base de donnée", font=("Arial", 14), command = self.ajouter_une_recherche).grid(row=6, column=0, columnspan= 2, sticky = "ew", padx=20, pady=20)

        self.entry_id = scrolledtext.ScrolledText(self.frame_recherche)
        self.entry_id.grid(row=0, column=1, columnspan=2, sticky="ew")

        self.entry_date = tk.Entry(self.frame_recherche)
        self.entry_date.grid(row=1, column=1, columnspan=2, sticky="ew")

        self.entry_profondeur = tk.Entry(self.frame_recherche)
        self.entry_profondeur.grid(row=2, column=1, columnspan=2, sticky="ew")

        self.entry_latitude = tk.Entry(self.frame_recherche)
        self.entry_latitude.grid(row=3, column=1, columnspan=2, sticky="ew")

        self.entry_longitude = tk.Entry(self.frame_recherche)
        self.entry_longitude.grid(row=4, column=1, columnspan=2, sticky="ew")

        self.entry_superficie =tk.Entry(self.frame_recherche)
        self.entry_superficie.grid(row=5, column=1, columnspan=2, sticky="ew")



    def ajouter_une_recherche(self):
        pass





    def voir_graphiques(self):
        pass






if __name__ == "__main__":
    app = Interface()
    app.mainloop()