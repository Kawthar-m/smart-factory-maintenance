# Tests für die Klasse Maschinenverwaltung
from models.maschine import Maschine, Fraese
from verwaltung.maschinen_verwaltung import Maschinenverwaltung

# leere Verwaltung anlegen

verwaltung = Maschinenverwaltung()
print(verwaltung.maschinen_dict)
print(len(verwaltung.maschinen_dict))

# Fraese hinzufügen
fraese1 = Fraese("M-01", "2026-11-18", "Halle 1", "in Betrieb")
verwaltung.maschine_hinzufuegen(fraese1)
print(len(verwaltung.maschinen_dict))
print(verwaltung.maschinen_dict["M-01"])

# Maschine mit kleingeschriebener ID hinzufügen

maschine2 = Maschine("m-02", "Fräse", "2026-05-18", "Halle 2", "in Betrieb")
verwaltung.maschine_hinzufuegen(maschine2)
print("M-02" in verwaltung.maschinen_dict)

# doppelte ID testen

try:
    fraese_doppelt = Fraese("M-01", "2026-01-10", "Halle 3", "in Betrieb")
    verwaltung.maschine_hinzufuegen(fraese_doppelt)
except ValueError as fehler:
    print("Fehler:", fehler)

# falschen Typ testen

try:
    verwaltung.maschine_hinzufuegen("M-03")
except TypeError as fehler:
    print("Fehler:", fehler)

print(len(verwaltung.maschinen_dict))

# Maschine suchen

gefunden = verwaltung.maschine_suchen("M-01")
print(gefunden)

gefunden = verwaltung.maschine_suchen("m-02")
print(gefunden)

gefunden = verwaltung.maschine_suchen("M-99")
print(gefunden)

try:
    verwaltung.maschine_suchen("")
except ValueError as fehler:
    print("Fehler:", fehler)

# Existenzprüfung

print(verwaltung.maschine_existiert("M-01"))
print(verwaltung.maschine_existiert("m-02"))
print(verwaltung.maschine_existiert("M-99"))

try:
    verwaltung.maschine_existiert("")
except ValueError as fehler:
    print("Fehler:", fehler)