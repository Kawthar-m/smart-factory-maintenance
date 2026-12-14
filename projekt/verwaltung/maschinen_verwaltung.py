# Verwaltung aller Maschinen
from models.maschine import Maschine

class Maschinenverwaltung:
    def __init__(self):
        self.maschinen_dict = {}

    def maschine_hinzufuegen(self, neue_maschine):
        if not isinstance(neue_maschine, Maschine):
            raise TypeError("Fehler bei der Eingabe: keine Maschine")

        maschinen_id = neue_maschine.maschinen_id

        if maschinen_id in self.maschinen_dict:
            raise ValueError(f"Maschine {maschinen_id} ist bereits vorhanden")

        self.maschinen_dict[maschinen_id] = neue_maschine