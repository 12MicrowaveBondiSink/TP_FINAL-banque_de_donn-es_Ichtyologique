from decimal import Decimal
from constante import SEXE

class DonneePoisson:
    def __init__(self):
        # L'espèce du poisson en texte
        self.espece = None
        # Le poid du poisson en kilogrammes
        self.poid = None
        # La taille du poisson en centimètres
        self.taille = None
        # La latitude géographique par rapport à l'équateur en degrées
        self.latitude = None
        # La longitude géographique par rapport au méridien de Greenwich en degrées
        self.longitude= None
        # Le sexe du poisson en texte
        self.sexe = None
        # La santé du poisson en booléan
        self.sante = None
        # Un description de l'état de santé du poisson en texte
        self.niveau_sante = None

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
        if not nouveau_latitude.strip():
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
        if not nouveau_longitude.strip():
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
    def __init__(self):
        # La durée de la recherche en jours
        self.temps = None
        # La superficie du plan d'eau à analyser en hectares
        self.superficie = None
        # La profondeur du plan d'eau à analyser en mètres
        self.profondeur = None

    @property
    def temps(self):
        return self.__temps
    @property
    def superficie(self):
        return self.__superficie
    @property
    def profondeur(self):
        return self.__profondeur

    @temps.setter
    def temps(self, nouveau_temps):
        # Vérification que la valeur peut se transformer en decimal
        try:
            nouveau_temps = Decimal(nouveau_temps)
        except Exception:
            raise ValueError("Le temps doit être en decimal")
        self.__temps = nouveau_temps
    @superficie.setter
    def superficie(self, nouveau_superficie):
        # Vérification que la valeur peut se transformer en decimal
        try:
            nouveau_superficie = Decimal(nouveau_superficie)
        except Exception:
            raise ValueError("La superficie doit être en decimal")
        self.__superficie = nouveau_superficie
    @profondeur.setter
    def profondeur(self, nouveau_profondeur):
        # Vérification que la valeur peut se transformer en decimal
        try:
            nouveau_profondeur = Decimal(nouveau_profondeur)
        except Exception:
            raise ValueError("La profondeur doit être en decimal")
        self.__profondeur = nouveau_profondeur
