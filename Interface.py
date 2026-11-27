import tkinter as tk
from tkinter import ttk, filedialog, messagebox, scrolledtext
from constante import SEXE

class Poisson(tk.Tk):
    def __init__(self):
        # Initialisation de tkinter et de l'interface
        super().__init__()
        self.title("menu données poisson")
        self.geometry("700x400")
        self.creer_widgets()


    def creer_widgets(self):
        # Titre de la page
        (tk.Label(self, text="Gestion des données ichtyologique", font=("Arial", 16, "bold"))
         .place(relx=0.5, rely=0.05, anchor="center", relwidth=0.7, relheight=0.05))
        (tk.Label(self, text="Entrez les détails sur votre poisson dans les encadrés suivants:")
         .place(relx=0.5, rely=0.1, anchor="center", relwidth=0.7, relheight=0.05))
        # Entrée Espèce
        frame_espece = tk.LabelFrame(self, text="Espèce du spécimen", font=("Arial", 8, "bold"))
        frame_espece.place(relx=0.5, rely=0.175, anchor="center", relwidth=0.9, relheight=0.1)
        self.entry_nom = scrolledtext.ScrolledText(frame_espece)
        self.entry_nom.place(relx=0.5, rely=0.47, anchor="center", relwidth=0.98, relheight=0.9)
        # Entrée Poid
        frame_espece = tk.LabelFrame(self, text="Poid du spécimen", font=("Arial", 8, "bold"))
        frame_espece.place(relx=0.5, rely=0.275, anchor="center", relwidth=0.9, relheight=0.1)
        self.entry_nom = scrolledtext.ScrolledText(frame_espece)
        self.entry_nom.place(relx=0.5, rely=0.47, anchor="center", relwidth=0.98, relheight=0.9)
        # Entrée Taille
        frame_espece = tk.LabelFrame(self, text="Taille du spécimen", font=("Arial", 8, "bold"))
        frame_espece.place(relx=0.5, rely=0.375, anchor="center", relwidth=0.9, relheight=0.1)
        self.entry_nom = scrolledtext.ScrolledText(frame_espece)
        self.entry_nom.place(relx=0.5, rely=0.47, anchor="center", relwidth=0.98, relheight=0.9)
        # Entrée Latitude
        frame_espece = tk.LabelFrame(self, text="Latitude", font=("Arial", 8, "bold"))
        frame_espece.place(relx=0.5, rely=0.475, anchor="center", relwidth=0.9, relheight=0.1)
        self.entry_nom = scrolledtext.ScrolledText(frame_espece)
        self.entry_nom.place(relx=0.5, rely=0.47, anchor="center", relwidth=0.98, relheight=0.9)
        # Entrée Longitude
        frame_espece = tk.LabelFrame(self, text="Longitude", font=("Arial", 8, "bold"))
        frame_espece.place(relx=0.5, rely=0.575, anchor="center", relwidth=0.9, relheight=0.1)
        self.entry_nom = scrolledtext.ScrolledText(frame_espece)
        self.entry_nom.place(relx=0.5, rely=0.47, anchor="center", relwidth=0.98, relheight=0.9)
        # Entrée Sexe
        frame_espece = tk.LabelFrame(self, text="Sexe du spécimen", font=("Arial", 8, "bold"))
        frame_espece.place(relx=0.25, rely=0.675, anchor="center", relwidth=0.4, relheight=0.1)
        self.entry_nom = ttk.Combobox(frame_espece, values=SEXE, state="readonly")
        self.entry_nom.set(SEXE[0])
        self.entry_nom.place(relx=0.5, rely=0.47, anchor="center", relwidth=0.905, relheight=0.9)
        # Entrée Santé
        frame_espece = tk.LabelFrame(self, text="Santé du spécimen", font=("Arial", 8, "bold"))
        frame_espece.place(relx=0.75, rely=0.675, anchor="center", relwidth=0.4, relheight=0.1)
        self.entry_nom = scrolledtext.ScrolledText(frame_espece)
        self.entry_nom.place(relx=0.5, rely=0.47, anchor="center", relwidth=0.98, relheight=0.9)










if __name__ == "__main__":
    app = Poisson()
    app.mainloop()