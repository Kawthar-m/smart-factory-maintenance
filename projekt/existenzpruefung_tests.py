# Tests für die Existenzprüfung in der Sensorverwaltung
from models import validierung
from models.maschine import Fraese
from models.sensormessung import Sensormessung
from verwaltung.maschinen_verwaltung import Maschinenverwaltung
from verwaltung.sensor_verwaltung import Sensorverwaltung
from models.wartungsereignis import Wartungsereignis, Schweregrad
from verwaltung.wartungs_verwaltung import Wartungsverwaltung

# Verwaltungen anlegen

maschinenverwaltung = Maschinenverwaltung()
sensorverwaltung = Sensorverwaltung(maschinenverwaltung)

# eine Maschine registrieren

fraese1 = Fraese("M-01", "2026-11-18", "Halle 1", "in Betrieb")
maschinenverwaltung.maschine_hinzufuegen(fraese1)

zeitstempel = validierung.konvertiere_zeitstempel("2026.12.15 10:30")

# Messung für registrierte Maschine

messung1 = Sensormessung("M-01", zeitstempel, 120, 298.1, 308.6, 1551, 42.8, 0)
sensorverwaltung.messung_hinzufuegen(messung1)
print(len(sensorverwaltung.messungen_nach_maschine_suchen("M-01")))

# Messung für nicht registrierte Maschine

try:
    messung2 = Sensormessung("M-99", zeitstempel, 120, 298.1, 308.6, 1551, 42.8, 0)
    sensorverwaltung.messung_hinzufuegen(messung2)
except ValueError as fehler:
    print("Fehler:", fehler)

print(len(sensorverwaltung.messungen_nach_maschine_suchen("M-99")))

# Existenzprüfung in der Wartungsverwaltung

wartungsverwaltung = Wartungsverwaltung(sensorverwaltung, maschinenverwaltung)

wartung1 = Wartungsereignis("M-01", zeitstempel, 120, "wartung abgeschlossen",
                            Schweregrad.NIEDRIG, "Werkzeug gewechselt")
wartungsverwaltung.wartung_hinzufuegen(wartung1)
print(len(wartungsverwaltung.wartungen_nach_maschine_suchen("M-01")))

try:
    wartung2 = Wartungsereignis("M-99", zeitstempel, 120, "wartung abgeschlossen",
                                Schweregrad.NIEDRIG, "Werkzeug gewechselt")
    wartungsverwaltung.wartung_hinzufuegen(wartung2)
except ValueError as fehler:
    print("Fehler:", fehler)

print(len(wartungsverwaltung.wartungen_nach_maschine_suchen("M-99")))