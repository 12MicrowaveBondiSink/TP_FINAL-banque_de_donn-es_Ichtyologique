from decimal import Decimal
from constante import SEXE
from datetime import datetime
from tkinter import messagebox

class DonneePoisson:
    def __init__(self, espece, poids, taille, latitude, longitude, sexe, sante, niveau_sante):
        # L'espèce du poisson en texte
        self.espece = espece
        # Le poid du poisson en kilogrammes
        self.poids = poids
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
    def poids(self):
        return self.__poids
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

    @poids.setter
    def poids(self, poids):
        # Vérification que la valeur peut se transformer en decimal
        try:
            Decimal(poids)
        except Exception:
            raise ValueError("Le poid doit être en decimal")
        self.__poids = poids

    @taille.setter
    def taille(self, taille):
        # Vérification que la valeur peut se transformer en decimal
        try:
            Decimal(taille)
        except Exception:
            raise ValueError("La taille doit être en decimal")
        self.__taille = taille
    @latitude.setter
    def latitude(self, latitude):
        # Vérification que ce n'est pas vide
        if not latitude:
            raise ValueError("La latitude ne peut pas être vide")
        # Vérification que c'est une liste
        if not isinstance(latitude, list):
            raise ValueError("La latitude doit être une liste")
        # Vérification que les valeurs peut se transformer en decimal
        for valeur in latitude:
            try:
                Decimal(valeur)
            except Exception:
                raise ValueError("La latitude doit être en decimal")
        self.__latitude = str(latitude)

    @longitude.setter
    def longitude(self, longitude):
        # Vérification que ce n'est pas vide
        if not longitude:
            raise ValueError("La longitude ne peut pas être vide")
        # Vérification que c'est une liste
        if not isinstance(longitude, list):
            raise ValueError("La longitude doit être une liste")
        # Vérification que les valeurs peut se transformer en decimal
        for i, valeur in enumerate(longitude):
            try:
               Decimal(valeur)
            except Exception:
                raise ValueError("La longitude doit être en decimal")

        self.__longitude = str(longitude)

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
        self.__niveau_sante = str(nouveau_niveau_sante)

class DonneeRecherche:
    def __init__(self, db, id_poissons, date, profondeur, latitude, longitude, superficie=0):
        # La durée de la recherche en jours
        self.db = db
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
        # Vérification que ce n'est pas vide
        if not id_poissons:
            raise ValueError("Les id ne peut pas être vide")
        # Vérification que c'est une liste
        if not isinstance(id_poissons, list):
            raise ValueError("Les id doivent être dans une liste")
        # Vérification que les valeurs peuvent se transformer en int
        for valeur in id_poissons:
            try:
               int(valeur)
            except ValueError:
                raise ValueError("Les id sont des nombres positifs")
        for valeur in id_poissons:
            print(valeur)
            print(type(valeur))
            if not self.db.rechercher_poisson(int(valeur)):
                raise ValueError(f"L'id {valeur} n'est pas dans la base de donnée. Veuillez ajouter tous les poissons avant la recherche")

        self.__id_poissons = str(id_poissons)

    @date.setter
    def date(self, date):
        try:
            date_valide = datetime.strptime(date.strip(), "%Y/%m/%d")
            if date_valide.strftime("%Y/%m/%d") != date:
                print(date_valide.strftime("%Y/%m/%d"), date)
                raise ValueError
        except ValueError:
            raise ValueError("La date est du mauvais format")
        self.__date = date

    @profondeur.setter
    def profondeur(self, profondeur):
        if "-" in profondeur:
            try:
                p = list(map(int, profondeur.split("-")))
                if p[0] > p[1]:
                    raise ValueError

            except Exception:
                raise ValueError("La date est du mauvais format")
        else:
            try:
                profondeur = Decimal(profondeur)
            except Exception:
                raise ValueError("La profondeur doit être en decimal")
        self.__profondeur = str(profondeur)

    @latitude.setter
    def latitude(self, latitude):
        try:
            Decimal(latitude)
        except Exception:
            raise ValueError("La latitude doit être en decimal")

        self.__latitude = latitude

    @longitude.setter
    def longitude(self, longitude):
        try:
            Decimal(longitude)
        except Exception:
            raise ValueError("La longitude doit être en decimal")

        self.__longitude = longitude

    @superficie.setter
    def superficie(self, superficie):
        try:
            Decimal(superficie)
        except Exception:
            raise ValueError("La superficie doit être en decimal")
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




