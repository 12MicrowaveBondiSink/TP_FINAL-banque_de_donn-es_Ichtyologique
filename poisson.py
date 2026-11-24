import tkinter as tk
from tkinter import messagebox
import json, csv

class Interface(tk.Tk):
    def __init__(self):
        super().__init__()
        self.title
        self.geometry
        self.init_widgets()










class App():
    def __init__(self):
        self.espece = None
        self.poid = None
        self.taille = None
        self.coordonnee_x = None
        self.coordonnee_y = None
        self.sexe = None
        self.sante = None
        self.niveau_sante = None



    @property
    def espece(self):
        return self.__espece
    @property
    def espece(self):
        return self.__poid
    @property
    def taille(self):
        return self.__taille
    @property
    def coordonnee_x(self):
        return self.__coordonnee_x
    @property
    def coordonnee_y(self):
        return self.__coordonnee_y
    @property
    def sexe(self):
        return self.__sexe
    @property
    def sante(self):
        return self.__sante
    @property
    def niveau_sante(self):
        return self.__niveau_sante

    @espece.setter
    def espece(self, nouveau_espece):
        self.__espece = nouveau_espece
    @taille.setter
    def taille(self, nouveau_taille):
        self.__taille = nouveau_taille
    @coordonnee_x.setter
    def coordonnee_x(self, nouveau_coordonnee_x):
        self.__coordonnee_x = nouveau_coordonnee_x
    @coordonnee_y.setter
    def coordonnee_y(self, nouveau_coordonnee_y):
        self.__coordonnee_y = nouveau_coordonnee_y
    @sexe.setter
    def sexe(self, nouveau_sexe):
        self.__sexe = nouveau_sexe
    @sante.setter
    def sante(self, nouveau_sante):
        self.__sante = nouveau_sante
    @niveau_sante.setter
    def niveau_sante(self, nouveau_niveau_sante):
        self.__niveau_sante = nouveau_niveau_sante
