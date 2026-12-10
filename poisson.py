import tkinter as tk
from tkinter import ttk, filedialog, messagebox, scrolledtext
from constante import SEXE, OUINON
from classes_donnees import DonneePoisson

class Poisson(tk.Tk):
    def __init__(self, db):
        # Initialisation de tkinter et de l'interface
        super().__init__()
        self.db = db

    def creer_widgets(self):
        self.deiconify()
        self.title("menu données poisson")
        self.geometry("700x400")
        # Titre de la page
        (tk.Label(self, text="Gestion des données ichtyologique", font=("Arial", 16, "bold"))
         .place(relx=0.5, rely=0.05, anchor="center", relwidth=0.7, relheight=0.05))
        (tk.Label(self, text="Entrez les détails sur votre poisson dans les encadrés suivants:")
         .place(relx=0.5, rely=0.1, anchor="center", relwidth=0.7, relheight=0.05))
        # Entrée Espèce
        self.frame_espece = tk.LabelFrame(self, text="Quelle est l'espèce du spécimen? (nom scientifique)", font=("Arial", 8, "bold"))
        self.frame_espece.place(relx=0.5, rely=0.175, anchor="center", relwidth=0.9, relheight=0.1)
        self.entry_espece = tk.Entry(self.frame_espece)
        self.entry_espece.place(relx=0.5, rely=0.47, anchor="center", relwidth=0.98, relheight=0.9)
        # Entrée Poid
        self.frame_poid = tk.LabelFrame(self, text="Quelle est le poid du spécimen? (en kg)", font=("Arial", 8, "bold"))
        self.frame_poid.place(relx=0.5, rely=0.275, anchor="center", relwidth=0.9, relheight=0.1)
        self.entry_poid = tk.Entry(self.frame_poid)
        self.entry_poid.place(relx=0.5, rely=0.47, anchor="center", relwidth=0.98, relheight=0.9)
        # Entrée Taille
        self.frame_taille = tk.LabelFrame(self, text="Quelle est la taille du spécimen? (en cm)", font=("Arial", 8, "bold"))
        self.frame_taille.place(relx=0.5, rely=0.375, anchor="center", relwidth=0.9, relheight=0.1)
        self.entry_taille = tk.Entry(self.frame_taille)
        self.entry_taille.place(relx=0.5, rely=0.47, anchor="center", relwidth=0.98, relheight=0.9)
        # Entrée Latitude
        self.frame_latitude = tk.LabelFrame(self, text="Quelles sont les latitudes qu'on a retrouvé ce spécimen? (en degrés)", font=("Arial", 8, "bold"))
        self.frame_latitude.place(relx=0.5, rely=0.475, anchor="center", relwidth=0.9, relheight=0.1)
        self.entry_latitude = scrolledtext.ScrolledText(self.frame_latitude)
        self.entry_latitude.place(relx=0.5, rely=0.47, anchor="center", relwidth=0.98, relheight=0.9)
        # Entrée Longitude
        self.frame_longitude = tk.LabelFrame(self, text="Quelles sont les longitudes qu'on a retrouvé ce spécimen? (en degrés)", font=("Arial", 8, "bold"))
        self.frame_longitude.place(relx=0.5, rely=0.575, anchor="center", relwidth=0.9, relheight=0.1)
        self.entry_longitude = scrolledtext.ScrolledText(self.frame_longitude)
        self.entry_longitude.place(relx=0.5, rely=0.47, anchor="center", relwidth=0.98, relheight=0.9)
        # Entrée Sexe
        self.frame_sexe = tk.LabelFrame(self, text="Quelle est le sexe du spécimen?", font=("Arial", 8, "bold"))
        self.frame_sexe.place(relx=0.275, rely=0.675, anchor="center", relwidth=0.45, relheight=0.1)
        self.entry_sexe = ttk.Combobox(self.frame_sexe, values=SEXE, state="readonly")
        self.entry_sexe.set(SEXE[0])
        self.entry_sexe.place(relx=0.5, rely=0.47, anchor="center", relwidth=0.905, relheight=0.9)
        # Entrée Santé
        self.frame_sante = tk.LabelFrame(self, text="Est-ce que le spécimen est en santé?", font=("Arial", 8, "bold"))
        self.frame_sante.place(relx=0.725, rely=0.675, anchor="center", relwidth=0.45, relheight=0.1)
        self.entry_sante = ttk.Combobox(self.frame_sante, values=OUINON, state="readonly")
        self.entry_sante.set(OUINON[0])
        self.entry_sante.place(relx=0.5, rely=0.47, anchor="center", relwidth=0.905, relheight=0.9)
        self.entry_sante.bind("<<ComboboxSelected>>", self.on_combo_change)
        # Entrée Description Santé
        self.frame_description = tk.LabelFrame(self, text="Donnez un description du condition du poisson (optionnel)"
                                        , font=("Arial", 8, "bold"))
        self.entry_description = scrolledtext.ScrolledText(self.frame_description)
        self.entry_description.place(relx=0.5, rely=0.47, anchor="center", relwidth=0.98, relheight=0.9)
        # Boutons actions
        self.frame_button = tk.LabelFrame(self, text="Boutons d'actions", font=("Arial", 8, "bold"))
        self.frame_button.place(relx=0.5, rely=0.9, anchor="center", relwidth=0.9, relheight=0.15)
        self.button_confirmer = ttk.Button(self.frame_button, text="Confirmer", command=self.confirmer)
        self.button_confirmer.place(relx=0.75, rely=0.47, anchor="center", relwidth=0.45, relheight=0.9)
        self.button_annuler = ttk.Button(self.frame_button, text="Annuler", command=lambda:self.fermer())
        self.button_annuler.place(relx=0.25, rely=0.47, anchor="center", relwidth=0.45, relheight=0.9)

    def on_combo_change(self, event=None):
        """ Active s'il y a un changement dans le Combobox de santé pour placer le
        frame de description au besoin. """
        if self.entry_sante.current():
            self.frame_description.place(relx=0.5, rely=0.775, anchor="center", relwidth=0.9, relheight=0.1)
        else:
            self.frame_description.place_forget()

    def confirmer(self):
        entree_espece = self.entry_espece.get()
        entree_poid = self.entry_poid.get()
        entree_taille = self.entry_taille.get()
        entree_latitude = self.entry_latitude.get("1.0", "end-1c").splitlines()
        entree_longitude = self.entry_longitude.get("1.0", "end-1c").splitlines()
        entree_sexe = self.entry_sexe.get()
        entree_sante = bool(self.entry_sante.current())
        entree_description = self.entry_description.get("1.0", "end-1c").splitlines()
        try:
            poisson = DonneePoisson(entree_espece,entree_poid, entree_taille, entree_latitude,
                             entree_longitude, entree_sexe, entree_sante, entree_description)
            id = self.db.ajouter_poisson(poisson)
            messagebox.showinfo("Succès",
                                f"Votre poisson a été ajouté à la base de donnée avec succès. L'ID de votre poisson est {id}")
            self.fermer()
        except Exception as e:
            messagebox.showwarning("Erreur du poisson", str(e))

    def fermer(self):
        self.entry_espece.delete(0, "end")
        self.entry_poid.delete(0, "end")
        self.entry_taille.delete(0, "end")
        self.entry_latitude.delete("1.0", "end-1c")
        self.entry_longitude.delete("1.0", "end-1c")
        self.entry_sexe.delete(0, "end")
        self.withdraw()








if __name__ == "__main__":
    app = Poisson()
    app.mainloop()