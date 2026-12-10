from decimal import Decimal
from constante import SEXE
from datetime import datetime
from tkinter import messagebox

class DonneePoisson:
    def __init__(self, espece, poids, taille, latitude, longitude, sexe, sante, niveau_sante):
        # L'espèce du poisson en texte
        self.espece = espece
        # Le poid du poisson en kilogrammes
        self.poid = poids
        # La taille du poisson en centimètres
        self.taille = taille
        # La latitude géographique par rapport à l'équateur en degrées
        self.latitude = latitude
        # La longitude géographique par rapport au méridien de Greenwich en degrées
        self.longitude = longitude
        # Le sexe du poisson en texte
        self.sexe = sexe
        # La santé du poisson en booléan
        self.sante = sante
        # Un description de l'état de santé du poisson en texte
        self.niveau_sante = niveau_sante

    @property
    def espece(self):
        return self.__espece
    @property
    def poid(self):
        return self.__poid
    @property
    def taille(self):
        return self.__taille
    @property
    def latitude(self):
        return self.__latitude
    @property
    def longitude(self):
        return self.__longitude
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
        # Vérification que ce n'est pas vide
        if not nouveau_espece.strip():
            raise ValueError("L'espèce ne peut pas être vide")
        # Vérification que ce n'est que composés de lettres et d'espaces
        if not all(lettre.isalpha() or lettre == " " for lettre in nouveau_espece):
            raise ValueError("L'espèce doit être composé de lettres ou d'espaces")
        self.__espece = nouveau_espece

    @poid.setter
    def poid(self, nouveau_poid):
        # Vérification que la valeur peut se transformer en decimal
        try:
            nouveau_poid = Decimal(nouveau_poid)
        except Exception:
            raise ValueError("Le poid doit être en decimal")
        self.__poid = nouveau_poid

    @taille.setter
    def taille(self, nouveau_taille):
        # Vérification que la valeur peut se transformer en decimal
        try:
            nouveau_taille = Decimal(nouveau_taille)
        except Exception:
            raise ValueError("La taille doit être en decimal")
        self.__taille = nouveau_taille

    @latitude.setter
    def latitude(self, nouveau_latitude):
        # Vérification que ce n'est pas vide
        if not nouveau_latitude:
            raise ValueError("La latitude ne peut pas être vide")
        # Vérification que c'est une liste
        if not isinstance(nouveau_latitude, list):
            raise ValueError("La latitude doit être une liste")
        # Vérification que les valeurs peut se transformer en decimal
        for i, valeur in enumerate(nouveau_latitude):
            try:
                valeur = Decimal(valeur)
                nouveau_latitude[i] = valeur
            except Exception:
                raise ValueError("La latitude doit être en decimal")
        self.__latitude = nouveau_latitude

    @longitude.setter
    def longitude(self, nouveau_longitude):
        # Vérification que ce n'est pas vide
        if not nouveau_longitude:
            raise ValueError("La longitude ne peut pas être vide")
        # Vérification que c'est une liste
        if not isinstance(nouveau_longitude, list):
            raise ValueError("La longitude doit être une liste")
        # Vérification que les valeurs peut se transformer en decimal
        for i, valeur in enumerate(nouveau_longitude):
            try:
                valeur = Decimal(valeur)
                nouveau_longitude[i] = valeur
            except Exception:
                raise ValueError("La longitude doit être en decimal")
        self.__longitude = nouveau_longitude

    @sexe.setter
    def sexe(self, nouveau_sexe):
        # Vérification que la valeur est un des sexes possibles
        if not nouveau_sexe in SEXE:
            raise ValueError("Le sexe doit être un des sexes possibles")
        self.__sexe = nouveau_sexe

    @sante.setter
    def sante(self, nouveau_sante):
        # Vérification que la valeur est un booléan
        if not isinstance(nouveau_sante, bool):
            raise ValueError("La santé doit être en booléan")
        self.__sante = nouveau_sante

    @niveau_sante.setter
    def niveau_sante(self, nouveau_niveau_sante):
        # Aucune vérification nécéssaire
        self.__niveau_sante = nouveau_niveau_sante


class DonneeRecherche:
    def __init__(self, id_poissons, date, profondeur, latitude, longitude, superficie):
        # La durée de la recherche en jours
        self.id_poissons = id_poissons
        self.date = date
        self.profondeur = profondeur  # La profondeur de l'eau recherché en m
        self.latitude = latitude
        self.longitude = longitude
        self.superficie = superficie  # La superficie du plan d'eau à analyser en km²



    @property
    def id_poissons(self):
        return self.__id_poissons
    @property
    def date(self):
        return self.__date
    @property
    def profondeur(self):
        return self.__profondeur
    @property
    def latitude(self):
        return self.__latitude
    @property
    def longitude(self):
        return self.__longitude
    @property
    def superficie(self):
        return self.__superficie

    @id_poissons.setter
    def id_poissons(self, id_poissons):
        print(id_poissons)
        self.__id_poissons = id_poissons

    @date.setter
    def date(self, date):
        try:
            date_valide = datetime.strptime(date, "%Y-%m-%d")
            if date_valide.strftime("%Y-%m-%d") != date:
                raise ValueError
        except ValueError:
            messagebox.showerror("Date invalide", "La date doit être au format AAAA-MM-JJ.")
            return None
        self.__date = date

    @profondeur.setter
    def profondeur(self, profondeur):
        if "-" in profondeur:
            try:
                self.profondeur = list(map(int, profondeur.split("-")))
                if self.profondeur[0] > self.profondeur[1]:
                    raise ValueError

            except ValueError:
                return None
        self.__profondeur = profondeur

    @latitude.setter
    def latitude(self, latitude):
        self.__latitude = latitude

    @longitude.setter
    def longitude(self, longitude):
        self.__longitude = longitude

    @superficie.setter
    def superficie(self, superficie):
        self.__superficie = superficie

class DonneeUtilisateur:
    def __init__(self, mot_passe, nom, prenom, date_naissance):
        # Le mot de passe de l'utilisateur
        self.mot_passe = mot_passe
        # Le nom de l'utilisateur
        self.nom = nom
        # Le prenom de l'utilisateur
        self.prenom = prenom
        # La date de naissance
        self.date_naissance = date_naissance

    @property
    def mot_passe(self):
        return self.__mot_passe
    @property
    def nom(self):
        return self.__nom
    @property
    def prenom(self):
        return self.__prenom
    @property
    def date_naissance(self):
        return self.__date_naissance

    @mot_passe.setter
    def mot_passe(self, mot_passe):
        # Verification que ce n'est pas vide
        if not mot_passe.strip():
            raise ValueError("Le mot de passe ne peut pas etre vide")
        self.__mot_passe = mot_passe.strip()
    @nom.setter
    def nom(self, nom):
        # Verification que ce n'est pas vide
        if not nom.strip():
            raise ValueError("Le nom ne peut pas etre vide")
        self.__nom = nom.strip()
    @prenom.setter
    def prenom(self, prenom):
        # Verification que ce n'est pas vide
        if not prenom.strip():
            raise ValueError("Le prenom ne peut pas etre vide")
        self.__prenom = prenom.strip()
    @date_naissance.setter
    def date_naissance(self, date_naissance):
        if not date_naissance.strip():
            raise ValueError("Le date na naissance ne peut pas etre vide")
        if not date_naissance.strip().alnum():
            raise ValueError("Le date na naissance doit etre compose de lettre et de chiffres")
        self.__date_naissance = date_naissance




