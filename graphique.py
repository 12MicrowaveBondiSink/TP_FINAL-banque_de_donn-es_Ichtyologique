
from poisson import *
import tkinter as tk
from tkinter import ttk
from matplotlib.figure import Figure
from matplotlib.backends.backend_tkagg import FigureCanvasTkAgg
from mpl_toolkits.basemap import Basemap
import numpy as np
import matplotlib.pyplot as plt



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
        self.type_graphique = tk.StringVar(value="Nuage de points")
        header_frame = ttk.Frame(self)
        header_frame.grid(row=0, column=0, sticky="ew", padx=10, pady=10)

        lbl_type = ttk.Label(header_frame, text="Type de graphique :")
        lbl_type.grid(row=0, column=0, padx=5)

        # Menu déroulant pour choisir le type de graphique
        combo = ttk.Combobox(header_frame, textvariable=self.type_graphique,
                             values=["Nuage de points", "Nuage flouté"], state="readonly")
        combo.grid(row=0, column=1)

        # Bouton pour tracer le graphique sélectionné
        btn = ttk.Button(header_frame, text="Tracer", command=self.mettre_a_jour_graphe)
        btn.grid(row=0, column=2, padx=10)


    def mettre_a_jour_graphe(self):
        """Met Ã  jour le graphique en fonction du type choisi"""

        fig = Figure(figsize=(8, 5))
        ax = fig.add_subplot(1,1,1)

        m = Basemap(projection='kav7', lon_0=0, resolution='c', ax=ax)
        m.drawmapboundary(fill_color='aqua')
        m.fillcontinents(color='0.7', lake_color='aqua')
        m.drawcoastlines(linewidth=0.5)
        m.drawparallels(np.arange(-90., 99., 30.))
        m.drawmeridians(np.arange(-180., 180., 60.))


        canvas = FigureCanvasTkAgg(fig, master=self)
        canvas.draw()
        canvas.get_tk_widget().grid(row = 1, column = 0, sticky="nsew", padx=10, pady=10)