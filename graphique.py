import tkinter as tk
from tkinter import ttk, messagebox
from matplotlib.figure import Figure
from matplotlib.backends.backend_tkagg import FigureCanvasTkAgg
from mpl_toolkits.basemap import Basemap
import numpy as np



class Graphique(tk.Tk):
    def __init__(self, db):
        # Initialisation de tkinter et de l'interface
        super().__init__()
        self.db = db


    def creer_widgets(self):
        self.deiconify()
        self.title("Visualisation de graphiques scientifiques")
        self.geometry("800x600")

        # Configuration de la grille principale
        self.columnconfigure(0, weight=1)
        self.rowconfigure(1, weight=1)

        # Variable Tkinter pour le type de graphique
        self.type_graphique = tk.StringVar(value="Nuage de points", master=self)
        self.espece = tk.StringVar(value="Katsuwonus pelamis", master=self)
        self.sante = tk.StringVar(value="Peu importe", master = self)
        self.especes = [espece[0] for espece in self.db.rechercher_especes()]

        print(self.especes)

        header_frame = ttk.Frame(self)
        header_frame.grid(row=0, column=0, sticky="ew", padx=10, pady=10)
        header_frame.rowconfigure([0,1,2], weight=1)

        lbl_type = ttk.Label(header_frame, text="Type de graphique :")
        lbl_type.grid(row=0, column=0, padx=5, sticky = "w")

        # Menu déroulant pour choisir le type de graphique
        combo = ttk.Combobox(header_frame, textvariable=self.type_graphique,
                             values=["Nuage de points", "Nuage flouté"], state="readonly")
        combo.grid(row=0, column=1, sticky = "w")
        lbl_espece = tk.Label(header_frame, text= "Espèce : ")
        lbl_espece.grid(row=0, column=2, padx=5, sticky = "w")
        combo_espece = ttk.Combobox(header_frame, textvariable=self.espece, values = self.especes, state="readonly")
        combo_espece.grid(row=0, column=3, sticky = "w")

        lbl_sante = tk.Label(header_frame, text="Sante : ")
        lbl_sante.grid(row=1, column=2, padx=5, sticky = "w")
        combo_sante = ttk.Combobox(header_frame, textvariable=self.sante,values = ["En santé", "Malade", "Peu importe"], state="readonly")
        combo_sante.grid(row=1, column=3, sticky = "w")

        lbl_profondeur = ttk.Label(header_frame, text="Profondeur x-x (optionnelle):")
        lbl_profondeur.grid(row=1, column=0, padx=5, sticky = "w")
        self.entry_profondeur = tk.Entry(header_frame)
        self.entry_profondeur.grid(row=1, column=1, sticky = "w")

        # Bouton pour tracer le graphique sélectionné
        btn = ttk.Button(header_frame, text="Tracer", command=self.mettre_a_jour_graphe)
        btn.grid(row=0, column=4, padx=10)
        tk.Button(header_frame, text = "Fermer", command = self.withdraw).grid(row=1, column=4, padx=10)



    def mettre_a_jour_graphe(self):
        """Met Ã  jour le graphique en fonction du type choisi"""
        try:
            liste_profondeur = None
            if self.entry_profondeur.get().strip():
                profondeur = self.entry_profondeur.get().strip()
                liste_profondeur = [int(valeur) for valeur in profondeur.split("-")]
                if int(liste_profondeur[0]) <= 0 or int(liste_profondeur[1]) < int(liste_profondeur[0]):
                    raise ValueError
        except Exception:
            messagebox.showwarning("Erreur","Veuillez entrer un range de profondeur réaliste")
            return
        if self.sante.get() == "En santé":
            sante = 1
        elif self.sante.get() == "Malade":
            sante = 0
        else:
            sante = "Peu importe"
        print(self.sante.get())
        points = self.db.retourner_coordonnees(espece = self.espece.get(), sante = sante, profondeur = liste_profondeur)


        fig = Figure(figsize=(8, 5))
        ax = fig.add_subplot(1,1,1)

        m = Basemap(projection='kav7', lon_0=0, resolution='c', ax=ax)
        m.drawmapboundary(fill_color='aqua')
        m.fillcontinents(color='0.7', lake_color='aqua')
        m.drawcoastlines(linewidth=0.5)
        m.drawparallels(np.arange(-90., 99., 30.))
        m.drawmeridians(np.arange(-180., 180., 60.))
        lats = [float(p[0]) for p in points]
        lons = [float(p[1]) for p in points]
        if lats:
            x, y = m(lons, lats)
            m.plot(x, y, 'ro', ms=2)



        canvas = FigureCanvasTkAgg(fig, master=self)
        canvas.draw()
        canvas.get_tk_widget().grid(row = 3, column = 0, sticky="nsew", padx=10, pady=10)