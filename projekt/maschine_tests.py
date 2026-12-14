# Tests für die Klassen Maschine und Fraese
from models.maschine import Maschine, Fraese

# eine Maschine anlegen und anzeigen lassen

fraese = Maschine("M-01", "Fräse", "2026-11-18", "Halle 1", "in Betrieb")
print(fraese.maschinen_id)
print(fraese.maschinentyp)
print(fraese.installationsdatum)
print(fraese.standort)
print(fraese.betriebsstatus)

# eine zweite Maschine anlegen

fraese2 = Maschine("M-02", "Fräse", "2026-05-18", "Halle 2", "in Betrieb")

print(fraese.standort)
print(fraese2.standort)


#  Status ändern

print(fraese.betriebsstatus)
fraese.status_aendern("Wartung")
print(fraese.betriebsstatus)

# Maschine anzeigen

print(fraese)
print(fraese2)

# Fräse mit Vererbung anlegen

fraese3 = Fraese("M-03", "2026-07-23", "Halle 3", "in Betrieb")
print(fraese3)
print(fraese3.wartungsintervall)
print(isinstance(fraese3, Maschine))

# Eingabeprüfung testen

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

try:
    fraese6 = Fraese("M-06", "2026-01-10", "Halle 4", "in Betrieb", -100)
except ValueError as fehler:
    print("Fehler:", fehler)

try:
    fraese7 = Fraese("M-07", "2026-01-10", "Halle 4", "in Betrieb", 0 )
except ValueError as fehler:
    print("Fehler:", fehler)

# to_dict testen

print(fraese2.to_dict())
print(fraese3.to_dict())

