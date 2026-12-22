import math
from models import validierung
from datetime import datetime,timezone # Mapping tabelle

class Sensormessung:
   def __init__(self,maschinen_id,zeitstempel,betriebsstunden, lufttemperatur,prozesstemperatur,drehzahl,drehmoment,werkzeugverschleiss):
      self.maschinen_id = validierung.pruefe_maschinen_id(maschinen_id)

      zeitstempel = validierung.konvertiere_zeitstempel(zeitstempel)   #diese Methode soll in andere Schicht geschrieben
      self.zeitstempel = validierung.pruefe_zeitstempel(zeitstempel)
       
      self.betriebsstunden = validierung.pruefe_nicht_negative_zahl(betriebsstunden,"Betriebsstunden") #operating_hours  float
      
      self.lufttemperatur =validierung.pruefe_nicht_negative_zahl(lufttemperatur,"Lufttemperatur",null_erlaubt=False)         # in Kelvin 0k=-273,15 c
      
      self.prozesstemperatur=  validierung.pruefe_nicht_negative_zahl(prozesstemperatur,"Prozesstemperatur",null_erlaubt=False)     # in Kelvin
      
      self.drehzahl = validierung.pruefe_nicht_negative_zahl(drehzahl,"Drehzahl")   #  rotational_speed in U/min

      self.drehmoment = validierung.pruefe_nicht_negative_zahl(drehmoment,"Drehmoment")  # torque in Nm
                 
      self.werkzeugverschleiss = validierung.pruefe_nicht_negative_zahl(werkzeugverschleiss,"Werkzuegverschleiss") #  tool_wear   in Minuten

   def __str__(self):
       return (
           f"\n--- Messung ---\n"
           f"Maschine: {self.maschinen_id}\n"
           f"Zeitstempel: {self.zeitstempel:%d.%m.%Y %H:%M}\n"
           f"Betriebsstunden: {self.betriebsstunden} h\n"
           f"Lufttemperatur: {self.lufttemperatur} K\n"
           f"Prozesstemperatur: {self.prozesstemperatur} K\n"
           f"Drehzahl: {self.drehzahl} U/min\n"
           f"Drehmoment: {self.drehmoment} Nm\n"
           f"Werkzeugverschleiß: {self.werkzeugverschleiss} min" )


   def to_dict(self):
       return {
         "maschinen_id" :self.maschinen_id  ,           
         "zeitstempel" :self.zeitstempel.isoformat(),                 
         "betriebsstunden" :self.betriebsstunden ,        
         "lufttemperatur":self.lufttemperatur,           
         "prozesstemperatur":self.prozesstemperatur ,  
         "drehzahl":self.drehzahl ,                     
         "drehmoment":self.drehmoment ,                
         "werkzeugverschleiß":self.werkzeugverschleiss
       }
 