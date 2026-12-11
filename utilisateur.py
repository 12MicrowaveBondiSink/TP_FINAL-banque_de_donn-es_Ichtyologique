import tkinter as tk
from Gestion_SQLite import Sqlite
from classes_donnees import DonneeUtilisateur

class Utilisateur(tk.Tk):
    def __init__(self):
        # Initialisation de tkinter et de l'interface
        super().__init__()
        self.title("Utilisateur")
        self.geometry("300x300")
        self.creer_widgets()
        self.sq = Sqlite()

    def creer_widgets(self):
        # Titre de la page
        (tk.Label(self, text="Creation de compte", font=("Arial", 12, "bold"))
         .place(relx=0.5, rely=0.05, anchor="center", relwidth=0.7, relheight=0.05))
        (tk.Label(self, text="Entrez les détails de votre compte:")
         .place(relx=0.5, rely=0.1, anchor="center", relwidth=0.7, relheight=0.05))
        self.frame_nom = tk.LabelFrame(self, text="Quelle est votre nom?",
                                          font=("Arial", 8, "bold"))
        self.frame_nom.place(relx=0.5, rely=0.2, anchor="center", relwidth=0.9, relheight=0.15)
        self.entry_nom = tk.Entry(self.frame_nom)
        self.entry_nom.place(relx=0.5, rely=0.47, anchor="center", relwidth=0.98, relheight=0.9)

        self.frame_prenom = tk.LabelFrame(self, text="Quelle est votre prenom?", font=("Arial", 8, "bold"))
        self.frame_prenom.place(relx=0.5, rely=0.35, anchor="center", relwidth=0.9, relheight=0.15)
        self.entry_prenom = tk.Entry(self.frame_prenom)
        self.entry_prenom.place(relx=0.5, rely=0.47, anchor="center", relwidth=0.98, relheight=0.9)

        self.frame_mot_passe = tk.LabelFrame(self, text="Quelle est votre mot de passe?", font=("Arial", 8, "bold"))
        self.frame_mot_passe.place(relx=0.5, rely=0.50, anchor="center", relwidth=0.9, relheight=0.15)
        self.entry_mot_passe = tk.Entry(self.frame_mot_passe)
        self.entry_mot_passe.place(relx=0.5, rely=0.47, anchor="center", relwidth=0.98, relheight=0.9)

        self.frame_naissance = tk.LabelFrame(self, text="Quelle est votre date de naissance?", font=("Arial", 8, "bold"))
        self.frame_naissance.place(relx=0.5, rely=0.65, anchor="center", relwidth=0.9, relheight=0.15)
        self.entry_naissance = tk.Entry(self.frame_naissance)
        self.entry_naissance.place(relx=0.5, rely=0.47, anchor="center", relwidth=0.98, relheight=0.9)

        self.frame_button = tk.LabelFrame(self, text="Boutons d'actions", font=("Arial", 8, "bold"))
        self.frame_button.place(relx=0.5, rely=0.9, anchor="center", relwidth=0.9, relheight=0.15)
        self.button_confirmer = tk.Button(self.frame_button, text="Confirmer", command=self.confirmer)
        self.button_confirmer.place(relx=0.125, rely=0.47, anchor="center", relwidth=0.24, relheight=0.9)
        self.button_annuler = tk.Button(self.frame_button, text="Annuler", command=self.annuler)
        self.button_annuler.place(relx=0.50, rely=0.47, anchor="center", relwidth=0.24, relheight=0.9)
        self.button_delete = tk.Button(self.frame_button, text="Delete", command=self.delete)
        self.button_delete.place(relx=0.875, rely=0.47, anchor="center", relwidth=0.24, relheight=0.9)

    def delete(self):
        user = DonneeUtilisateur(
            self.entry_mot_passe.get(), self.entry_nom.get(),
            self.entry_prenom.get(), self.entry_naissance.get())
        self.sq.supprimer_employe(self.entry_prenom.get(),self.entry_nom.get() ,self.entry_mot_passe.get())

    def confirmer(self):
        user = DonneeUtilisateur(
            self.entry_mot_passe.get(), self.entry_nom.get(),
            self.entry_prenom.get(), self.entry_naissance.get())
        self.sq.creer_employee(self.entry_mot_passe.get(),
                               self.entry_prenom.get(), self.entry_nom.get(),self.entry_naissance.get())

    def annuler(self):
        self.destroy()

if __name__ == "__main__":
    app = Utilisateur()
    app.mainloop()


