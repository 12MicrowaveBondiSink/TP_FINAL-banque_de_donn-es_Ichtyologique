import tkinter as tk
from tkinter import messagebox, scrolledtext
from poisson import Poisson
from classes_donnees import DonneeRecherche

class Recherches(tk.Tk):
    def __init__(self, db):
        # Initialisation de tkinter et de l'interface
        super().__init__()
        self.db = db
    def creer_widgets(self):
        self.deiconify()
        self.title("menu données poisson")
        self.geometry("800x400")

        self.columnconfigure(0, weight=1)
        self.columnconfigure(1, weight=1)
        self.rowconfigure([1,2,3,4,5,6], weight=1)
        self.rowconfigure(0, weight=1)


        tk.Label(self, text="Id de poissons trouvés : ", font=("Arial", 8)).grid(row=0, column=0,sticky="w", padx=5,pady=5)
        tk.Label(self, text="Date (AAAA/MM/DD) : ", font=("Arial", 8)).grid(row=1, column=0,sticky="w", padx=5, pady=5)
        tk.Label(self, text="Profondeur (m)  : ", font=("Arial", 8)).grid(row=2, column=0, sticky="w",padx=5, pady=5)
        tk.Label(self, text="Latitude en degrés : ", font=("Arial", 8)).grid(row=3, column=0,sticky="w", padx=5,pady=5)
        tk.Label(self, text="Longitude en degrés : ", font=("Arial", 8)).grid(row=4, column=0,sticky="w", padx=5,pady=5)
        tk.Label(self, text="Superficie (km² et optionnelle): ", font=("Arial", 8)).grid(row=5,column=0,sticky="w",padx=5, pady=5)

        tk.Button(self, text="Ajouter la recherche à la base de donnée", font=("Arial", 8),
                  command=self.ajouter_une_recherche).grid(row=6, column=1, sticky="ew", padx=20, pady=20)
        tk.Button(self, text="Annuler", font=("Arial", 8),
                  command=lambda:self.fermer()).grid(row=6, column=0, sticky="ew", padx=20, pady=20)

        self.entry_id = scrolledtext.ScrolledText(self, width=30, height=5, font=("Arial", 9))
        self.entry_id.grid(row=0, column=1, columnspan=2, sticky="ew")

        self.entry_date = tk.Entry(self)
        self.entry_date.grid(row=1, column=1, columnspan=2, sticky="ew")

        self.entry_profondeur = tk.Entry(self)
        self.entry_profondeur.grid(row=2, column=1, columnspan=2, sticky="ew")

        self.entry_latitude = tk.Entry(self)
        self.entry_latitude.grid(row=3, column=1, columnspan=2, sticky="ew")

        self.entry_longitude = tk.Entry(self)
        self.entry_longitude.grid(row=4, column=1, columnspan=2, sticky="ew")

        self.entry_superficie = tk.Entry(self)
        self.entry_superficie.grid(row=5, column=1, columnspan=2, sticky="ew")

        self.entry_id_modification = tk.Entry(self)
        self.entry_id_modification.grid(row=6, column=1, columnspan=2, sticky="ew")



    def ajouter_une_recherche(self):
        id = self.entry_id.get("1.0", "end-1c").splitlines()
        try:
            recherche = DonneeRecherche(self.db, id, self.entry_date.get(),
                                        self.entry_profondeur.get(), self.entry_latitude.get(), self.entry_longitude.get(),
                                        self.entry_superficie.get())
            id_recherche = self.db.ajouter_recherche(recherche)
            messagebox.showinfo("Succès",
                                f"Votre recherche a été ajouté avec succès, votre id de recherche est {id_recherche}")
            self.fermer()
        except Exception as e:
            messagebox.showwarning("Erreur", str(e))
    def fermer(self):
        self.entry_id.delete("1.0", "end-1c")
        self.entry_date.delete(0, "end")
        self.entry_profondeur.delete(0, "end")
        self.entry_latitude.delete(0, "end")
        self.entry_longitude.delete(0, "end")
        self.entry_superficie.delete(0, "end")
        self.withdraw()
