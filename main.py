import tkinter as tk
from tkinter import ttk, messagebox, filedialog
from classes_donnees import*
from Gestion_SQLite import *
import json, csv


class Interface(tk.Tk):
    def __init__(self):
        super().__init__()
        self.db = Sqlite()
        self.main_win = tk.Tk()
        self.main_win.withdraw()
        self.db.creer_employee("1234","Admin", "Charbonneau", "2026-11-24")
        self.login()


    def login(self):
        self.login_win = tk.Toplevel(self.main_win)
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
        tk.Button(self.login_win, text="Confirmer", command= lambda: self.confirmer_login()).grid(row=3, column=0, columnspan=2, sticky="ew", padx=10, pady=10)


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



if __name__ == "__main__":
    app = Interface()
    app.mainloop()