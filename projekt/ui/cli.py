from models import validierung
from models.sensormessung import Sensormessung
from models.wartungsereignis import Wartungsereignis,Schweregrad
from models.maschine import Fraese

# Hilfs Funktionen
def frage_zahl(name, null_erlaubt=True):
    while True:
            eingabe = input(f"{name}: ").strip()
            eingabe = eingabe.replace(",",".")
            try :
                zahl = float(eingabe)
            except:
                 print("Bitte eine gültige Zahl eingeben!")
                 continue
            try:
              return validierung.pruefe_nicht_negative_zahl(zahl, name, null_erlaubt)
            except (ValueError, TypeError) as fehler:
                print("Ungültiger Wert:", fehler)

def frage_zeitstempel():
    while True:
        try:
            eingabe = input("Zeitstempel (JJJJ.MM.TT HH:MM): ")
            return validierung.konvertiere_zeitstempel(eingabe)
        except (ValueError, TypeError) as fehler:
            print("Ungültiger Zeitstempel:", fehler)

def frage_maschinen_id():
    while True:
        try:
            eingabe = input("Maschinen-ID: ")
            return validierung.pruefe_maschinen_id(eingabe)
        except (ValueError, TypeError) as fehler:
            print("Fehler:", fehler)

# Hilfs Funktionen für Wartungs

def frage_schweregrad():
    optionen = { 
        "1": Schweregrad.NIEDRIG,
        "2": Schweregrad.MITTEL,
        "3": Schweregrad.HOCH,
        "4": Schweregrad.KRITISCH}
    while True:
        print("1. Niedrig")
        print("2. Mittel")
        print("3. Hoch")
        print("4. Kritisch")
        auswahl = input("Schweregrad auswählen: ").strip()
        if auswahl in optionen:
            return optionen[auswahl]
        print("Ungültige Auswahl! Bitte erneut versuchen.")

# Hilfsfunktionen für Maschinen

def frage_betriebsstatus():
    optionen = {
        "1": "in Betrieb",
        "2": "Wartung",
        "3": "außer Betrieb"}
    while True:
        print("1. in Betrieb")
        print("2. Wartung")
        print("3. außer Betrieb")
        auswahl = input("Betriebsstatus auswählen: ").strip()
        if auswahl in optionen:
            return optionen[auswahl]
        print("Ungültige Auswahl! Bitte erneut versuchen.")

# Menüs Funktionen
def sensor_menue(sensorverwaltung):
   while True:                                                    
      print("\n==== Sensorverwaltung ====")                                
      print("1. Sensormessung hinzufügen")                                                                      
      print("2. Messungen einer Maschine anzeigen")                                             
      print("3. Nach Betriebsstunden filtern")   
      print("0. Zurück")

      auswahl = input("Auswahl: ").strip()
      if auswahl == "1":
          try:                                                                     
             maschinen_id = frage_maschinen_id()                                                                      
             # Existenzprüfung für Maschine soll hier eingeführt                   
             zeitstempel = frage_zeitstempel()                                     
             betriebsstunden = frage_zahl("Betriebsstunde")                        
             lufttemperatur = frage_zahl("Lufttemperatur",null_erlaubt=False)      
             prozesstemperatur = frage_zahl("Prozesstemperatur",null_erlaubt=False)
             drehzahl = frage_zahl("Drehzahl")                                     
             drehmoment = frage_zahl("Drehmoment")                                 
             werkzeugverschleiss = frage_zahl("Werkzeugverschleiß" )                
             messung = Sensormessung(maschinen_id,zeitstempel, betriebsstunden, lufttemperatur
                                     ,prozesstemperatur,drehzahl, drehmoment,werkzeugverschleiss )

             sensorverwaltung.messung_hinzufuegen(messung)                    
             print("Sensormessung erfolgreich hinzugefügt!",messung.to_dict())
          except (ValueError, TypeError) as fehler:                           
                  print("Fehler:", fehler)  

      elif auswahl == "2":      
                                                               
             maschinen_id = frage_maschinen_id()                                       
             messungen = sensorverwaltung.messungen_nach_maschine_suchen( maschinen_id)        
             if not messungen:                                                                         
                     print("Keine Messungen vorhanden") 
             else:
                 for messung in messungen:
                     print(messung.to_dict())

      elif auswahl == "3":                                                          
          min_stunden = frage_zahl("Mindestbetriebsstunden")                         
          messungen = sensorverwaltung.nach_min_Betriebsstunden_filtern( min_stunden)
          if not messungen:                                                          
              print("Keine passenden Messungen gefunden")                             
          else:                                                                      
             for messung in messungen:                                               
                print(messung.to_dict())  

      elif auswahl == "0":
         break
      
      else:
         print("Ungültige Auswahl")


def wartungs_menue(wartungsverwaltung):
   while True:
        print("\n===== Wartungsverwaltung =====")
        print("1. Wartung hinzufügen")
        print("2. Wartungen anzeigen")
        print("3. Nach Störungsart filtern")
        print("4. Nach Schweregrad filtern")
        print("5. Nach Betriebsstunden filtern")
        print("6. Wartungsfälligkeit prüfen")
        print("0. Zurück")
        auswahl = input("Auswahl: ").strip()
        if auswahl == "1":
          try:                                           
            maschinen_id = frage_maschinen_id()          
            zeitstempel = frage_zeitstempel()            
            betriebsstunden = frage_zahl("Betriebsstunden")

            print("1. Wartung abgeschlossen")            
            print("2. Störung erfassen")                 
            art = input("Auswahl: ").strip()             
            if art == "1":                               
              vorfall_typ = "wartung abgeschlossen"      
            elif art == "2":                                       
                vorfall_typ = input("Störungsart: ")                
            else:                                                  
              raise ValueError("Ungültige Ereignisart")
                               
            schweregrad = frage_schweregrad()  

            notizen = input("Technikernotizen: ") 
                  
            wartung = Wartungsereignis(maschinen_id, zeitstempel,betriebsstunden
                                         ,vorfall_typ, schweregrad, notizen)
                 
            wartungsverwaltung.wartung_hinzufuegen(wartung)                     
            print("Wartungsereignis erfolgreich hinzugefügt!",wartung.to_dict())
          except (ValueError, TypeError) as fehler:                             
                 print("Fehler:", fehler)                                           

        elif auswahl == "2":
          maschinen_id = frage_maschinen_id()                                        
          wartungen = wartungsverwaltung.wartungen_nach_maschine_suchen(maschinen_id)
          if not wartungen:                                                          
               print("Keine Wartungsereignisse vorhanden")                            
          else:                                                                      
            for wartung in wartungen:                                                
               print(wartung.to_dict())   

        elif auswahl == "3":  
          try:                                                                 
               stoerungsart = input("Störungsart: ")                              
               maschinen_id = input("Maschinen-ID (Enter = alle Maschinen): ").strip()
               if not maschinen_id:                                               
                maschinen_id = None                                              
               else:                                                              
                 maschinen_id = validierung.pruefe_maschinen_id(maschinen_id)    
               stoerungsart = validierung.pruefe_vorfall(stoerungsart)            
               ergebnis = wartungsverwaltung.nach_stoerungsart_filtern( stoerungsart)
               if not ergebnis:                                                   
                   print("Keine passenden Störungsart gefunden")           
               else:                                                              
                for wartung in ergebnis:                                        
                  print(wartung.to_dict())                                                
          except (ValueError, TypeError) as fehler:                                   
                  print("Fehler:", fehler) 
          
        elif auswahl == "4":
           try:                                                                               
             schweregrad = frage_schweregrad()                                                
             maschinen_id = input("Maschinen-ID (Enter = alle Maschinen): ").strip()          
             if not maschinen_id:                                                             
               maschinen_id = None                                                            
             else:                                                                            
                maschinen_id = validierung.pruefe_maschinen_id( maschinen_id)                 
             ergebnis = wartungsverwaltung.nach_schweregrad_filtern(schweregrad, maschinen_id)
             if not ergebnis:                                                                 
                print("Keine passenden Schweregrad gefunden")                          
             else:                                                                            
               for wartung in ergebnis:                                                       
                 print(wartung.to_dict())                                                                                                                                   
           except (ValueError, TypeError) as fehler:                                                      
                 print("Fehler:", fehler)

        elif auswahl == "5": 
           min_stunden = frage_zahl("Mindestbetriebsstunden")                       
           wartungen = wartungsverwaltung.nach_betriebsstunden_filtern( min_stunden)
           if not wartungen:                                                        
             print("Keine passenden Wartungsereignisse gefunden")                   
           else:                                                                    
              for wartung in wartungen:                                             
                 print(wartung.to_dict())                                           

        elif auswahl == "6":            
             try:                                                                    
                 maschienen_id = input("Maschienen_ID: ")                            
                 ergebnis = wartungsverwaltung.wartung_faellig_pruefen(maschienen_id)
                 print(ergebnis)                                                                                                                      
             except(ValueError,TypeError) as fehler :                                
                 print("Fehler:",fehler)                                             

        elif auswahl == "0":  
            break          
        else:   
            print("Ungültige Auswahl")


def maschinen_menue(maschinenverwaltung):
    while True:
        print("\n===== MASCHINENVERWALTUNG =====")
        print("1. Maschine registrieren")
        print("2. Maschine suchen")
        print("0. Zurück")
        auswahl = input("Auswahl: ").strip()
        if auswahl == "1":
            try:
                maschinen_id = frage_maschinen_id()
                if maschinenverwaltung.maschine_existiert(maschinen_id):
                    raise ValueError(f"Maschine {maschinen_id} ist bereits vorhanden")
                installationsdatum = input("Installationsdatum (JJJJ-MM-TT): ").strip()
                standort = input("Standort: ").strip()
                betriebsstatus = frage_betriebsstatus()
                fraese = Fraese(maschinen_id, installationsdatum, standort, betriebsstatus)
                maschinenverwaltung.maschine_hinzufuegen(fraese)
                print("Maschine erfolgreich registriert!", fraese)
            except (ValueError, TypeError) as fehler:
                print("Fehler:", fehler)
        elif auswahl == "0":
            break
        else:
             print("Ungültige Auswahl")


# Main Funktion 
def starte_cli(maschinenverwaltung, sensorverwaltung , wartungsverwaltung):
     while True:
        print("\n===== SMART FACTORY =====")
        print("1. Maschinenverwaltung")
        print("2. Sensorverwaltung")
        print("3. Wartungsverwaltung")
        print("0. Beenden")
        auswahl = input("Auswahl: ").strip()
        if auswahl == "1":
            maschinen_menue(maschinenverwaltung)
        elif auswahl == "2":
            sensor_menue(sensorverwaltung)
        elif auswahl == "3":
            wartungs_menue(wartungsverwaltung)
        elif auswahl == "0":
            print("Programm beendet")
            break
        else:
            print("Ungültige Auswahl")
