from models.wartungsereignis import Wartungsereignis
from models.wartungsereignis import Ereignisart
from models import validierung
class Wartungsverwaltung:
    def __init__(self,sensor_verwaltung):
         self.wartungs_dict = {}
         self.sensor_verwaltung = sensor_verwaltung

    def ereignis_hinzufuegen(self,neueWartungs):
         if not isinstance(neueWartungs,Wartungsereignis):
              raise TypeError("Fehler beim Eingabe bitte gib alle entsprechende Eingabe richtig ")
         # Maschine überprüfen von Maschineverwaltung
         #if non raise ValueError                    
         maschinen_id = neueWartungs.maschinen_id
         if maschinen_id in self.wartungs_dict:
              self.wartungs_dict[maschinen_id].append(neueWartungs)
         else:
               self.wartungs_dict[maschinen_id]=[neueWartungs]  


#ereignisse_nach_maschine_suchen gibt Liste zurück
    def ereignisse_nach_maschine_suchen(self, maschinen_id, ereignisart=None):
        maschinen_id = validierung.pruefe_maschinen_id(maschinen_id)
        ereignisse = self.wartungs_dict.get(maschinen_id, [])
        if ereignisart is None:
            return ereignisse
        if not isinstance(ereignisart, Ereignisart):
            raise TypeError("Ungültige Ereignisart")
        return [ereignis for ereignis in ereignisse if ereignis.ereignisart == ereignisart]


    def nach_stoerungsart_filtern(self,stoerungsart,maschine_id = None): 
         stoerungsart  = validierung.pruefe_vorfall(stoerungsart)
         stoerungsart_liste = []
         if maschine_id is None:
              for ereignisliste in self.wartungs_dict.values():
                   for ereignis in ereignisliste:
                        if ereignis.vorfall_typ == stoerungsart and ereignis.ereignisart == Ereignisart.STOERUNG:
                             stoerungsart_liste.append(ereignis)
         else:
              ereignisse = self.ereignisse_nach_maschine_suchen(maschine_id)
              for ereignis in ereignisse:
                    if ereignis.vorfall_typ == stoerungsart and ereignis.ereignisart == Ereignisart.STOERUNG:
                           stoerungsart_liste.append(ereignis)
         return stoerungsart_liste                                   

    
    def nach_schweregrad_filtern(self,schweregrad,maschine_id=None):  #alle kritischen Ereignisse finden #mit eins und zwei Parameter(mit maschine_id)
          schweregrad = Wartungsereignis.pruefe_schweregrad(schweregrad)
          liste_gefiltert =[]
          if maschine_id is None:                                  
             for liste in self.wartungs_dict.values():     
                for ereignis in liste:                     
                    if ereignis.schweregrad == schweregrad and ereignis.ereignisart == Ereignisart.STOERUNG:                 
                               liste_gefiltert.append(ereignis)    
          else:
              maschine_id = validierung.pruefe_maschinen_id(maschine_id)        
              wartungen = self.wartungs_dict.get(maschine_id,[])
              for ereignis in wartungen :
                  if ereignis.schweregrad == schweregrad and ereignis.ereignisart == Ereignisart.STOERUNG:
                       liste_gefiltert.append(ereignis)
          return liste_gefiltert

#Entweder alle Wartungen oder alle Störungen anzeigen
    def nach_ereignisart_filtern(self,ereignisart):
             if not isinstance(ereignisart, Ereignisart):
                raise TypeError("Ungültige Ereignisart")
             ergebnis = []
             for ereignisliste in self.wartungs_dict.values():
                for ereignis in ereignisliste:
                     if ereignis.ereignisart == ereignisart:
                           ergebnis.append(ereignis)
             return ergebnis            


         
    def nach_betriebsstunden_filtern(self,min_betriebsstunden): #findet alle erreigniss ab einer bestimte betriebsstunde
         min_betriebsstunden= validierung.pruefe_nicht_negative_zahl(min_betriebsstunden,"Mindestbetriebsstunden")
         ergebnis = []
         for liste_wartungen in self.wartungs_dict.values():
              for ein_wartung in liste_wartungen:
                   if ein_wartung.betriebsstunden >= min_betriebsstunden:
                        ergebnis.append(ein_wartung)
         return ergebnis

    
    def letzte_ereignis_suchen(self,maschinen_id,ereignisart):
         ereignisse = self.ereignisse_nach_maschine_suchen(maschinen_id) 
         if ereignisse is not None:  #es soll ein Methode erstellen,um Ereignisart zu prüfen
            if  not isinstance(ereignisart,Ereignisart):
                 raise TypeError("Ungültige Ereignisart")  
         if not ereignisse:
              return None 
         letzte_ereignis = max(ereignisse,key = lambda wartung : wartung.zeitstempel)
         return letzte_ereignis


 
    def wartung_faellig_pruefen(self, maschinen_id, wartungsintervall=500):  #prüft ob ein geplanter Wartungs ansteht
          letzte_sensor_messung = self.sensor_verwaltung.letzte_messungen_suchen(maschinen_id)
          letzte_wartung = self.letzte_ereignis_suchen(maschinen_id,Ereignisart.WARTUNG)
          if letzte_sensor_messung is None:
               return{
                  "Status":"Keine Sensormessung vorhanden",
                  "Reststunden":None
               } 
          if letzte_wartung is None:
               return{
                  "Status":"Keine abgeschlossene Wartung gefunden",
                  "Reststunden":None                         
               }
          
         # Wie kann man Betriebsstunden berechnen ?

          stunden_seit_wartung =   letzte_sensor_messung.betriebsstunden - letzte_wartung.betriebsstunden
          if stunden_seit_wartung < 0 :
                 return{                                             
                    "Status":"Widersprüchlich Betriebsstunden",
                    "Reststunden":None    # None soll bei Ausgabe im main noch bearbeitet werden                           
                 }                                                 
          reststunden = wartungsintervall - stunden_seit_wartung
          if reststunden <0:
               status= "ueberfaellig"
          elif reststunden == 0 :
              status= "faellig"
          elif reststunden <= 50:
               status= "bald_faellig"
          else :
               status= "nicht_faellig"
          return {"Status":status , "Reststunden":reststunden} # return Dict


   
    def faellige_wartungen_suchen(self,bald_faellig=False):
       ergebnis = []
       for maschine in self.maschinenverwaltung.alle_maschinen():  # muss von Maschinenverwltung korregiert
           pruefung = self.wartung_faellig_pruefen(maschine.maschinen_id)
           status = pruefung["Status"]
           if bald_faellig :  #nur dei Wartungen die bald Wartung brauchen
                if status == "bald_faellig":
                      ergebnis.append((maschine.maschinen_id , pruefung))
           else:     
               if pruefung["Status"] in ("bald_faellig","faellig","ueberfaellig"):  # nicht_faellig ist nicht in Prüfung weil Wartung nicht erforderlich ist
                  ergebnis.append((maschine.maschinen_id , pruefung)) #speichert in die Liste ein Tupel(maschine.maschinen_id , Dict)
       ergebnis.sort(key= lambda eintrag: eintrag[1]["Reststunden"]) #sortieren : eintrag[1] für zweite Wert in Tupel , eintrag[1]["Reststunden"] für Dict    
       return ergebnis     


 
    def to_dict(self):
         return self.wartungs_dict
         