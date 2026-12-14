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

# eine Maschine anlegen und anzeigen lassen
#--- die fraese ist Test, wird später entfernt ---
fraese = Maschine("M-01", "Fräse", "2026-11-18", "Halle 1", "in Betrieb")
print(fraese.maschinen_id)
print(fraese.maschinentyp)
print(fraese.installationsdatum)
print(fraese.standort)
print(fraese.betriebsstatus)

# eine zweite Maschine anlegen
#--- die fraese2 ist Test, wird später entfernt ---
fraese2 = Maschine("M-02", "Fräse", "2026-05-18", "Halle 2", "in Betrieb")
# beide print's sind nur Test, wird später entfernt
print(fraese.standort)
print(fraese2.standort)


#  Status ändern
#--- nur Test, wird später entfernt ---
print(fraese.betriebsstatus)
fraese.status_aendern("Wartung")
print(fraese.betriebsstatus)

# Maschine anzeigen
#--- nur Test, wird später entfernt ---
print(fraese)
print(fraese2)

# Fräse mit Vererbung anlegen
#---nur Test, wird später entfernt ---
fraese3 = Fraese("M-03", "2026-07-23", "Halle 3", "in Betrieb")
print(fraese3)
print(fraese3.wartungsintervall)
print(isinstance(fraese3, Maschine))

# Eingabeprüfung testen
#---nur Test, wird später entfernt---
fraese4 = Maschine("m-04", "Fräse", "2026-01-10", "Halle 4", "in Betrieb")
print(fraese4.maschinen_id)

try:
    fraese4.status_aendern("kaputt")
except ValueError as fehler:
    print("Fehler:", fehler)

try:
    fraese5 = Maschine("", "Fräse", "2026-01-10", "Halle 4", "in Betrieb")
except ValueError as fehler:
    print("Fehler:", fehler)

# Wartungsintervall prüfen
#---nur Test, wird später entfernt
try:
    fraese6 = Fraese("M-06", "2026-01-10", "Halle 4", "in Betrieb", -100)
except ValueError as fehler:
    print("Fehler:", fehler)

try:
    fraese7 = Fraese("M-07", "2026-01-10", "Halle 4", "in Betrieb", 0 )
except ValueError as fehler:
    print("Fehler:", fehler)

#to_dict testen
#---nur Test, wird später entfernt
print(fraese2.to_dict())
print(fraese3.to_dict())

