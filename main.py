import tkinter as tk
from tkinter import messagebox
class Interface(tk.Tk):
    def __init__(self):
        super().__init__()
        self.title("gestion des produits")

        # Liste des objets Produit
        self.produits = []

        self.create_widgets()


if __name__ == "__main__":
    app = Interface()
    app.mainloop()