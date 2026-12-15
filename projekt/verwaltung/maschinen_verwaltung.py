# Verwaltung aller Maschinen
from models.maschine import Maschine
from models import validierung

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

    def maschine_suchen(self, maschinen_id):
        maschinen_id = validierung.pruefe_maschinen_id(maschinen_id)
        return self.maschinen_dict.get(maschinen_id, None)

    def maschine_existiert(self, maschinen_id):
        maschinen_id = validierung.pruefe_maschinen_id(maschinen_id)
        return maschinen_id in self.maschinen_dict