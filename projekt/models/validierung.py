import math
from datetime import datetime
from zoneinfo import ZoneInfo

ZEITZONE = ZoneInfo("Europe/Berlin")  #Konstante bestimmen 
def konvertiere_zeitstempel(eingabe):                                                      
      if  isinstance(eingabe,str):
           eingabe = eingabe.strip()
           formate =["%Y.%m.%d %H",
                     "%Y.%m.%d %H:%M",
                     "%Y.%m.%d %H:%M:%S"]
           for format in formate:
                try:
                  eingabe = datetime.strptime(eingabe,format)
                  break
                except ValueError:
                     continue
           else: 
                    raise ValueError("Ungültiges Datumsformat")  #for else Bedienung             
      if  not isinstance(eingabe,datetime):
           raise TypeError("Ungültiger Zeitstempel") 
      if eingabe.tzinfo is None:
           eingabe = eingabe.replace(tzinfo= ZEITZONE)                        
      return  eingabe.astimezone(ZEITZONE)   
  
#zum Anzeigen bei Benutzeroberfläche:print(self.zeitstempel.strftime("%d.%m.%Y %H:%M:%S %Z"))                                                                                                         
def pruefe_zeitstempel(zeitstempel): 
       if not isinstance(zeitstempel,datetime):                                                         
           raise TypeError("Zeitstempel muss vollständig als Datum und Uhrzeit angegeben werden")
       if zeitstempel.tzinfo is None or zeitstempel.utcoffset() is None:                                 
          raise ValueError("Zeitstempel benötigt eine Zeitzone") 
        
       return zeitstempel

def pruefe_maschinen_id(maschinen_id):                                                                      
    if not isinstance(maschinen_id,str):                       
        raise TypeError("Maschinen_ID muss Text sein")     
    if not maschinen_id.strip():                               
        raise ValueError ("Maschinen_ID darf nicht leer sein")
    return maschinen_id.strip().upper()   

def pruefe_nicht_negative_zahl(wert,name,null_erlaubt=True):                                  
        if isinstance(wert,bool) or not isinstance(wert,(int,float)): #weil Python bool als Unterklasse von int behandelt
            raise TypeError (f"{name} muss eine Zahl sein")   
        if not math.isfinite(wert):                          
            raise ValueError (f"{name} muss endlich sein")
        if wert<0:                                                          
            raise ValueError(f"{name} darf nicht negativ sein")             
        if not null_erlaubt and wert == 0:                                                   
                  raise ValueError(f"{name} darf nicht null sein")          
        return wert
       
def pruefe_vorfall(eingabe):
     if  not isinstance(eingabe , str):
           raise TypeError("Vorfall_typ muss Text sein")
     if not eingabe.strip():                                      
          raise ValueError("Vorfall_typ muss eingegeben werden")
     eingabe = " ".join(eingabe.split()).casefold() 
     return  eingabe                    #soll verbessert werden? 
     
def pruefe_techniker_notizen(eingabe):
     if eingabe is None :
          return "Keine Notizen vorhanden"            
     if not isinstance(eingabe,str):
          raise TypeError("Technikernotizen müssen Text sein")
     if not eingabe.strip():
          return "Keine Notizen vorhanden"
     return eingabe.strip()

      