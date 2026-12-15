from models.sensormessung import Sensormessung
from models import validierung
import math

class Sensorverwaltung:
    def __init__(self, maschinenverwaltung):
        self.messungen_dict = {}
        self.maschinenverwaltung = maschinenverwaltung

    def messung_hinzufuegen(self, neuSensormessung):
        if not isinstance(neuSensormessung, Sensormessung):
            raise TypeError("Fehler bei der Eingabe")

        maschinen_id = neuSensormessung.maschinen_id

        if not self.maschinenverwaltung.maschine_existiert(maschinen_id):
            raise ValueError(f"Maschine {maschinen_id} ist nicht registriert")

        if maschinen_id in self.messungen_dict:
            self.messungen_dict[maschinen_id].append(neuSensormessung)
        else:
            self.messungen_dict[maschinen_id] = [neuSensormessung]

    def messungen_nach_maschine_suchen(self,maschinen_id):
       maschinen_id = validierung.pruefe_maschinen_id(maschinen_id)
       return self.messungen_dict.get(maschinen_id,[])
    
    
        

    def nach_min_Betriebsstunden_filtern(self,min_betriebsstunden):
        min_betriebsstunden = validierung.pruefe_nicht_negative_zahl(min_betriebsstunden,"Mindestbetriebsstunden")
        
        ergebnis =[]
        for liste_messungen in self.messungen_dict.values():
            for sensor_messung in liste_messungen:
                if sensor_messung.betriebsstunden >= min_betriebsstunden:
                    ergebnis.append(sensor_messung) # oder sensor_messung.betriebsstunden?
        return ergebnis

    def letzte_messungen_suchen(self,maschinen_id):
        messungen = self.messungen_nach_maschine_suchen(maschinen_id)
        if not messungen:
            return None
        letzte_zeitstempel = max(messungen,key = lambda messung : messung.zeitstempel)   #lambda vergleicht jede zeitstemple von jeder objekt 
        return letzte_zeitstempel
    
        
    def to_dict(self):
        return self.messungen_dict












