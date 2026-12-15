from models.wartungsereignis import Wartungsereignis

from models import validierung
class Wartungsverwaltung:
    def __init__(self,sensor_verwaltung,maschinenverwaltung):
         self.wartungs_dict = {}
         self.sensor_verwaltung = sensor_verwaltung
         self.maschinenverwaltung = maschinenverwaltung

    def wartung_hinzufuegen(self, neue_wartung):
        if not isinstance(neue_wartung, Wartungsereignis):
            raise TypeError("Fehler bei der Eingabe")

        maschinen_id = neue_wartung.maschinen_id

        if not self.maschinenverwaltung.maschine_existiert(maschinen_id):
            raise ValueError(f"Maschine {maschinen_id} ist nicht registriert")

        if maschinen_id in self.wartungs_dict:
            self.wartungs_dict[maschinen_id].append(neue_wartung)
        else:
            self.wartungs_dict[maschinen_id] = [neue_wartung]

    def wartungen_nach_maschine_suchen(self,maschinen_id):
         maschinen_id = validierung.pruefe_maschinen_id(maschinen_id)
         return self.wartungs_dict.get(maschinen_id,[])


    def nach_stoerungsart_filtern(self,störungsart,maschine_id = None): 
         störungsart  = störungsart.casefold().strip()
         stoerungsart_liste = []
         if maschine_id is None:
              for wartungsliste in self.wartungs_dict.values():
                   for wartung in wartungsliste:
                        if wartung.vorfall_typ == störungsart:
                             stoerungsart_liste.append(wartung)
         else:
              wartung = self.wartungs_dict.get(maschine_id,[])
              for element in wartung:
                    if element.vorfall_typ == störungsart:
                           stoerungsart_liste.append(element)
         return stoerungsart_liste                                   

    
    def nach_schweregrad_filtern(self,schweregrad,maschine_id=None):  #alle kritischen Ereignisse finden #mit eins und zwei Parameter(mit maschine_id)
          schweregrad = Wartungsereignis.pruefe_schweregrad(schweregrad)
          liste_gefiltert =[]
          if maschine_id is None:                                  
             for wartungsliste in self.wartungs_dict.values():     
                for element in wartungsliste:                     
                    if element.schweregrad == schweregrad:                 
                               liste_gefiltert.append(element)    
          else:
              maschine_id = validierung.pruefe_maschinen_id(maschine_id)        
              wartungen = self.wartungs_dict.get(maschine_id,[])
              for element in wartungen :
                  if element.schweregrad == schweregrad:
                       liste_gefiltert.append(element)
          return liste_gefiltert

         
    def nach_betriebsstunden_filtern(self,min_betriebsstunden): #findet alle erreigniss ab einer bestimte betriebsstunde
         min_betriebsstunden= validierung.pruefe_nicht_negative_zahl(min_betriebsstunden,"Mindestbetriebsstunden")
         ergebnis = []
         for liste_wartungen in self.wartungs_dict.values():
              for ein_wartung in liste_wartungen:
                   if ein_wartung.betriebsstunden >= min_betriebsstunden:
                        ergebnis.append(ein_wartung)
         return ergebnis

    
    def letzte_wartung_suchen(self,maschinen_id):
         wartungs = self.wartungen_nach_maschine_suchen(maschinen_id) 
         if not wartungs:
              return None 
         letzte_wartung = max(wartungs,key = lambda wartung : wartung.zeitstempel)
         return letzte_wartung

    def letzte_abgeschlossene_wartung(self,maschinen_id):
          wartungs = self.wartungen_nach_maschine_suchen(maschinen_id)
          abgeschlossene_wartung_list = []
          for i in wartungs:
               if i.vorfall_typ == "wartung abgeschlossen":
                    abgeschlossene_wartung_list.append(i)
          if not abgeschlossene_wartung_list:
               return None          
          letzte_wartung = max(abgeschlossene_wartung_list,key = lambda wartung : wartung.zeitstempel)
          return letzte_wartung
 
    def wartung_faellig_pruefen(self, maschinen_id, wartungsintervall=500):  #prüft ob ein geplanter Wartungs ansteht
          letzte_sensor_messung = self.sensor_verwaltung.letzte_messungen_suchen(maschinen_id)
          letzte_wartung = self.letzte_abgeschlossene_wartung(maschinen_id)
          if letzte_sensor_messung is None:
               return "Keine Sensormessung vorhanden"
          if letzte_wartung is None:
               return"Keine abgeschlossene Wartung gefunden"

          stunden_seit_wartung =   letzte_sensor_messung.betriebsstunden - letzte_wartung.betriebsstunden
          if stunden_seit_wartung < 0 :
               return "Fehler: Betriebsstunden sind widersprüchlich da letzte Sensormessung kleiner als letzte Wartung"
          reststunden = wartungsintervall - stunden_seit_wartung
          if reststunden <0:
               return f"Wartung {reststunden} überfällig"
          elif reststunden == 0 :
              return "Wartung jetzt fällig"
          elif reststunden <= 50:
               return f"Achtung! Wartung in {reststunden} Stunden fällig"
          else :
               return f"Keine Wartung nötig. Noch {reststunden} Stunden"

 
    def to_dict(self):
         return self.wartungs_dict
         