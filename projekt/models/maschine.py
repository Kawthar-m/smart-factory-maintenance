# Maschinenvorlage erstellen

from models import validierung

BETRIEBSSTATUS = ["in Betrieb", "Wartung", "außer Betrieb"]

def pruefe_betriebsstatus(status):
    if status not in BETRIEBSSTATUS:
        raise ValueError(f"Ungültiger Betriebsstatus: {status}")
    return status

class Maschine:
    def __init__(self, maschinen_id, maschinentyp, installationsdatum,
                 standort, betriebsstatus):
        self.maschinen_id = validierung.pruefe_maschinen_id(maschinen_id)
        self.maschinentyp = maschinentyp
        self.installationsdatum = installationsdatum
        self.standort = standort
        self.betriebsstatus = pruefe_betriebsstatus(betriebsstatus)

    def status_aendern(self, neuer_status):
        self.betriebsstatus = pruefe_betriebsstatus(neuer_status)

    def __str__(self):
        return f"{self.maschinen_id}: {self.maschinentyp}, {self.standort}, {self.betriebsstatus}, installiert am {self.installationsdatum}"

    def to_dict(self):
        return{
            "maschinen_id": self.maschinen_id,
            "maschinentyp": self.maschinentyp,
            "installationsdatum": self.installationsdatum,
            "standort": self.standort,
            "betriebsstatus": self.betriebsstatus
        }

class Fraese(Maschine):
    def __init__(self, maschinen_id, installationsdatum,
                 standort, betriebsstatus, wartungsintervall=500):
        super().__init__(maschinen_id, "Fräse", installationsdatum, standort, betriebsstatus)
        self.wartungsintervall = validierung.pruefe_nicht_negative_zahl(wartungsintervall, "Wartungsintervall", null_erlaubt=False)

    def to_dict(self):
        daten = super().to_dict()
        daten["wartungsintervall"] =self.wartungsintervall
        return daten

