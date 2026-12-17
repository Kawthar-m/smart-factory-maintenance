from models.sensormessung import Sensormessung
from models.wartungsereignis import Wartungsereignis, Ereignisart, Schweregrad
from models.validierung import konvertiere_zeitstempel


def lade_testdaten(sensorverwaltung, wartungsverwaltung):

    # 1. Abgeschlossene Wartungen
    wartungen = [
        ("M001", "2026.10.01 10:00", 100, "Erste Wartung"),
        ("M001", "2026.11.01 10:00", 250, "Inspektion abgeschlossen"),
        ("M002", "2026.10.02 10:00", 150, "Kontrolle abgeschlossen"),
        ("M002", "2026.11.03 10:00", 300, "Ölwechsel abgeschlossen"),
        ("M003", "2026.11.05 10:00", 400, "Wartung abgeschlossen")
    ]

    for maschinen_id, datum, stunden, notizen in wartungen:
        wartung = Wartungsereignis(
            maschinen_id,
            konvertiere_zeitstempel(datum),
            stunden,
            "wartung abgeschlossen",
            None,
            notizen,
            Ereignisart.WARTUNG
        )

        wartungsverwaltung.ereignis_hinzufuegen(wartung)

    # 2. Störungen
    stoerungen = [
        ("M001", "2026.10.10 10:00", 170, "überhitzung", Schweregrad.HOCH),
        ("M001", "2026.12.01 12:00", 580, "vibration", Schweregrad.MITTEL),
        ("M002", "2026.10.20 09:00", 280, "motorschaden", Schweregrad.KRITISCH),
        ("M002", "2026.12.05 14:00", 640, "überhitzung", Schweregrad.HOCH),
        ("M003", "2026.12.10 11:00", 810, "vibration", Schweregrad.NIEDRIG)
    ]

    for maschinen_id, datum, stunden, vorfall, schweregrad in stoerungen:
        stoerung = Wartungsereignis(
            maschinen_id,
            konvertiere_zeitstempel(datum),
            stunden,
            vorfall,
            schweregrad,
            "Störung überprüft",
            Ereignisart.STOERUNG
        )

        wartungsverwaltung.ereignis_hinzufuegen(stoerung)

    # 3. Sensormessungen
    sensordaten = [
        ("M001", "2026.12.12 10:00", 600, 298, 308, 1450, 40, 100),
        ("M001", "2026.12.16 10:00", 710, 300, 310, 1500, 42, 120),
        ("M002", "2026.12.12 10:00", 730, 299, 309, 1400, 45, 130),
        ("M002", "2026.12.16 10:00", 820, 301, 311, 1550, 46, 145),
        ("M003", "2026.12.12 10:00", 800, 297, 307, 1350, 35, 90),
        ("M003", "2026.12.16 10:00", 900, 298, 308, 1450, 38, 110)
    ]

    for daten in sensordaten:
        maschinen_id, datum, stunden, luft, prozess, drehzahl, drehmoment, verschleiss = daten

        messung = Sensormessung(
            maschinen_id,
            konvertiere_zeitstempel(datum),
            stunden,
            luft,
            prozess,
            drehzahl,
            drehmoment,
            verschleiss
        )

        sensorverwaltung.messung_hinzufuegen(messung)