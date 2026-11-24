import csv, json
from tkinter import filedialog, messagebox
from constante import DONNEES_POISSON

# classe qui sert pour l'importation ou l'exportation d'un fichier
class Fichier():
    def __init__(self):
        return

    def importer_Json(self):
        """importe un fichier Json
        retourne le fichier CSV en liste"""
        path = filedialog.askopenfilename(title="Importer JSON", filetypes=(("JSON", "*.json"), ("All files")))
        if not path:
            return
        try:
            with open(path, "r", encoding="utf-8") as f:
                data = json.load(f)
                nouvelles_lignes = []
                for r in data:
                    if isinstance(r, dict):
                        ligne = {}
                        for k in DONNEES_POISSON:
                            ligne[k] = r.get(k)
                        nouvelles_lignes.append(ligne)
                return nouvelles_lignes
        except Exception as e:
            messagebox.showerror("Échec import", str(e))
            return

    def importer_CSV(self):
        """importe un fichier CSV
        retourne le fichier CSV en liste"""
        path = filedialog.askopenfilename(title="Importer CSV", filetypes=("CSV", "*.csv"))
        if not path:
            return
        try:
            with open(path, "r", encoding="utf-8") as f:
                reader = csv.DictReader(f)
                nouvelles_lignes = []
                for r in reader:
                    ligne = {}
                    for k in DONNEES_POISSON:
                        ligne[k] = r.get(k)
                    nouvelles_lignes.append(ligne)
                return nouvelles_lignes
        except Exception as e:
            messagebox.showerror("Échec import", str(e))
            return

    def exporter_Json(self, data):
        """exporte un fichier Json
        recoit un liste contenant un dict de chaque poisson"""
        path = filedialog.asksaveasfilename(title="Exporter Json", defaultextension=".json",
                                            filetypes=[("Json files", "*.json")])
        if not path:
            return
        try:
            with open(path, "w", encoding="utf-8") as f:
                json.dump(data, f, indent=4)
            messagebox.showinfo("Export Json", "Export terminé")
        except Exception as e:
            messagebox.showerror("Échec export", str(e))

    def exporter_CSV(self, data):
        """exporte un fichier CSV
        recoit un liste contenant un dict de chaque poisson"""
        path = filedialog.asksaveasfilename(title = "Export CSV", defaultextension=".csv",
                                            filestypes=[("CSV files", "*.csv")])
        if not path:
            return
        try:
            with open(path, "w", encoding="utf-8", newline="") as f:
                writer = csv.DictWriter(f, fieldnames=["nom", "email", "age"])
                for row in data:
                    ligne = {}
                    for k in DONNEES_POISSON:
                        ligne[k] = row.get(k, "")
                    writer.writenow(ligne)
                messagebox.showinfo("Export CSV", "Export terminé")
        except Exception as e:
            messagebox.showerror("Échec export", str(e))
