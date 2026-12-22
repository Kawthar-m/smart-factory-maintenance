from models import validierung
from models.sensormessung import Sensormessung
from models.wartungsereignis import Wartungsereignis,Schweregrad,Ereignisart
from datetime import datetime
from zoneinfo import ZoneInfo

# Hilfs Funktionen
def frage_zahl(name, null_erlaubt=True):
    while True:
            eingabe = input(f"{name}: ").strip()
            eingabe = eingabe.replace(",",".")
            try :
                zahl = float(eingabe)
            except ValueError:
                 print("Bitte eine gültige Zahl eingeben!")
                 continue
            try:
              return validierung.pruefe_nicht_negative_zahl(zahl, name, null_erlaubt)
            except (ValueError, TypeError) as fehler:
                print("Ungültiger Wert:", fehler)

# Für die normale Neuerfassung nicht mehr benötigt,
# da der Zeitstempel automatisch mit datetime.now() ermittelt wird.
# Für historische Datensätze vorerst beibehalten.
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


# Hilfs Funktionen für Wartungs/Störungs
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

def frage_stoerungsart():
    optionen = {
        "1": "Motorschaden",
        "2": "Überhitzung",
        "3": "Drehzahlproblem",
        "4": "Sensordefekt",
        "5": "Werkzeugverschleiß",
        "6": "Sonstige Störung"
    }
    while True:
        print("\n===== Störungsart auswählen =====")
        print(f"1. {optionen['1']:<25} 2. {optionen['2']}")
        print(f"3. {optionen['3']:<25} 4. {optionen['4']}")
        print(f"5. {optionen['5']:<25} 6. {optionen['6']}")
        auswahl = input("Auswahl: ").strip()
        if auswahl in optionen:
            return validierung.pruefe_vorfall(optionen[auswahl])
        print("Ungültige Auswahl! Bitte erneut versuchen.")

# Menüs Funktionen
def sensor_menue(sensorverwaltung,wartungsverwaltung):
   while True:                                                    
      print("\n==== Messungsverwaltung ====")
      print("1. Neue Messung anlegen")
      print("2. Messungen einer Maschine anzeigen")                                             
      print("3. Nach Betriebsstunden filtern")   
      print("0. Zurück")

      auswahl = input("Auswahl: ").strip()
      if auswahl == "1":
          try:                                                                     
             maschinen_id = frage_maschinen_id()                                                                      
             # Existenzprüfung für Maschine soll hier eingeführt
             # Zeitstempel automatisch
             zeitstempel = datetime.now(ZoneInfo("Europe/Berlin"))
             # Betriebsstunden vorläufig noch manuell, bis die Berechnung fertig ist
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
             warnung = wartungsverwaltung.wartung_faellig_pruefen(maschinen_id)
             print(warnung)    #Rückgabeformat muss bearbeitet werden (Rückgabeformat für alle Menüfunktionrn soll gleich sein)
          except (ValueError, TypeError) as fehler:                           
                  print("Fehler:", fehler)  

      elif auswahl == "2":                                                    
             maschinen_id = frage_maschinen_id()                                       
             messungen = sensorverwaltung.messungen_nach_maschine_suchen( maschinen_id)        
             if not messungen:                                                                         
                     print("Keine Messungen vorhanden") 
             else:
                 for messung in messungen:
                     print(messung)

      elif auswahl == "3":                                                          
          min_stunden = frage_zahl("Mindestbetriebsstunden")                         
          messungen = sensorverwaltung.nach_min_Betriebsstunden_filtern( min_stunden)
          if not messungen:                                                          
              print("Keine passenden Messungen gefunden")                             
          else:                                                                      
             for messung in messungen:                                               
                print(messung)
      elif auswahl == "0":
         break
      
      else:
         print("Ungültige Auswahl")

def wartungsuebersicht_menue(wartungsverwaltung):
    while True:
        print("\n--- Wartungsübersicht ---")
        print("1. Bald fällige Wartungen anzeigen")
        print("2. Alle Wartungswarnungen anzeigen")
        print("0. Zurück")
        auswahl = input("Auswahl: ").strip()
        if auswahl == "0":
            break
        elif auswahl == "1":
            ergebnis = wartungsverwaltung.faellige_wartungen_suchen(True)
        elif auswahl == "2":
            ergebnis = wartungsverwaltung.faellige_wartungen_suchen(False)
        else:
            print("Ungültige Auswahl!")
            continue
        if not ergebnis:
            print("Keine passenden Wartungswarnungen gefunden.")
            continue
        for maschinen_id, pruefung in ergebnis:
            print("----------------------")
            print("Maschine:", maschinen_id)
            print("Status:", pruefung["Status"])
            print("Reststunden:", pruefung["Reststunden"])

def wartungs_menue(wartungsverwaltung):
   while True:
        print("\n===== Wartungsverwaltung =====")
        print("1. Neue abgeschlossene Wartung anlegen")#
        print("2. Letzte 10 Wartungen anzeigen")#
        print("3. Wartungen einer Maschine suchen")#soll bearbeitet werden
        print("4. Nach Betriebsstunden filtern") #soll bearbeitet werden
        print("5. Wartungsfälligkeit einer Maschine prüfen")
        print("6. Wartungsübersicht anzeigen")
        

        print("0. Zurück")
        auswahl = input("Auswahl: ").strip()
        if auswahl == "1":
          try:                                           
            maschinen_id = frage_maschinen_id()          
            zeitstempel = datetime.now(ZoneInfo("Europe/Berlin"))
            # Betriebsstunden vorläufig noch manuell, bis die Berechnung fertig ist
            betriebsstunden = frage_zahl("Betriebsstunden")                                       
            notizen = input("Technikernotizen: ") 
                  
            wartung = Wartungsereignis(maschinen_id, zeitstempel,betriebsstunden
                                         ,"wartung abgeschlossen", None, notizen,Ereignisart.WARTUNG)
                 
            wartungsverwaltung.ereignis_hinzufuegen(wartung)                     
            print("Wartungsereignis erfolgreich hinzugefügt!",wartung.to_dict())
          except (ValueError, TypeError) as fehler:                             
                 print("Fehler:", fehler)                                           

        elif auswahl =="2":
           ereignisse =wartungsverwaltung.nach_ereignisart_filtern(Ereignisart.WARTUNG)
           ereignisse = sorted(ereignisse,key=lambda e:e.zeitstempel,reverse=True)
           for ereignis in ereignisse[:10]:                                                  
                print(ereignis)                                                                     
                print("------------------------------")    

        elif auswahl == "3":   
          maschinen_id = frage_maschinen_id()                                        
          wartungen = wartungsverwaltung.ereignisse_nach_maschine_suchen(maschinen_id,Ereignisart.WARTUNG)
          if not wartungen:                                                          
               print("Keine Wartungsereignisse vorhanden")                            
          else:                                                                      
            for wartung in wartungen:                                                
               print(wartung) 
                                                                                                                
        elif auswahl == "4": 
           min_stunden = frage_zahl("Mindestbetriebsstunden")                       
           wartungen = wartungsverwaltung.nach_betriebsstunden_filtern( min_stunden)
           if not wartungen:                                                        
             print("Keine passenden Wartungsereignisse gefunden")                   
           else:                                                                    
              for wartung in wartungen:                                             
                 print(wartung.to_dict())                                           

        elif auswahl == "5":            
             try:                                                                    
                 maschienen_id = input("Maschienen_ID: ")                            
                 ergebnis = wartungsverwaltung.wartung_faellig_pruefen(maschienen_id)
                 print(ergebnis)                                                                                                                      
             except(ValueError,TypeError) as fehler :                                
                 print("Fehler:",fehler)                                             

        elif auswahl == "6": #muss mit try except
            wartungsuebersicht_menue(wartungsverwaltung)


        elif auswahl == "0":  
            break          
        else:   
            print("Ungültige Auswahl")


def maschinen_menue():
    while True:
        print("\n===== Maschinenverwaltung =====")
        print("1. Maschine registrieren")
        print("2. Maschine suchen")
        print("0. Zurück")
        auswahl = input("Auswahl: ").strip()
        if auswahl == "0":
            break
        else:
             print("Ungültige Auswahl")


def stoerungs_menue(wartungsverwaltung):
 while True:                                   
     print("\n===== Störungsverwaltung =====")
     print("1. Neue Störung anlegen")
     print("2. Letzte 10 Störungen anzeigen")
     print("3. Störungen einer Maschine anzeigen") 
     print("4. Nach Störungsart filtern")
     print("5. Nach Schweregrad filtern") 
     print("0. Zurück")                        
     auswahl = input("Auswahl: ").strip()      
     if auswahl == "0": 
         break
     elif auswahl == "1":
         try:                                             
              maschinen_id = frage_maschinen_id()            
              zeitstempel = datetime.now(ZoneInfo("Europe/Berlin"))
              # Betriebsstunden vorläufig noch manuell, bis die Berechnung fertig ist
              betriebsstunden = frage_zahl("Betriebsstunden")
              vorfall_typ = frage_stoerungsart()
              schweregrad = frage_schweregrad() 
              notizen = input("Technikernotizen: ") 

              stoerung = Wartungsereignis(maschinen_id, zeitstempel,betriebsstunden                          
                                        , vorfall_typ,schweregrad, notizen,Ereignisart.STOERUNG) 
              wartungsverwaltung.ereignis_hinzufuegen(stoerung)                                  
              print("Störung erfolgreich hinzugefügt!")
              print(stoerung)

         except (ValueError, TypeError) as fehler:                                              
                    print("Fehler:", fehler)  

     elif auswahl == "2":   # muss mit try except
         ereignisse =wartungsverwaltung.nach_ereignisart_filtern(Ereignisart.STOERUNG)
         ereignisse = sorted(ereignisse,key=lambda e:e.zeitstempel,reverse=True)
         for ereignis in ereignisse[:10]:                                       
             print(ereignis)
             print("------------------------------")
      
     elif auswahl == "3":
          maschinen_id = frage_maschinen_id()                                                
          stoerungen = wartungsverwaltung.ereignisse_nach_maschine_suchen(maschinen_id,Ereignisart.STOERUNG)
          if not stoerungen:                                                                  
            print("Keine passenden Störungen gefunden")                                   
          else:                                                                                      
             for stoerung in stoerungen:                                                        
                print(stoerung)  

     elif auswahl == "4":                                                         
          try:                                                                            
               stoerungsart = frage_stoerungsart()
               maschinen_id = input("Maschinen-ID (Enter = alle Maschinen): ").strip()              
               if not maschinen_id:                                                                
                maschinen_id = None                                                  
               else:                                                                 
                  maschinen_id = validierung.pruefe_maschinen_id(maschinen_id)  

               stoerungsart = validierung.pruefe_vorfall(stoerungsart)               
               ergebnis = wartungsverwaltung.nach_stoerungsart_filtern( stoerungsart,maschinen_id)
               if not ergebnis:                                          
                   print("Keine passenden Störungen gefunden")         
               else:
                for ereignis in ergebnis:                                                     
                   print(ereignis)                               
                   print("------------------------------")                               
          except (ValueError, TypeError) as fehler:                      
                  print("Fehler:", fehler) 

    
     elif auswahl == "5":                                                                                                       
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
                  for ereignis in ergebnis:                                                                                                                          
                        print(ereignis)                                                                                                                                        
                        print("------------------------------")                                              
           except (ValueError, TypeError) as fehler:
                    print("Fehler:", fehler)  

     else:         
                print("Ungültige Auswahl")   





# Main Funktion 
def starte_cli(sensorverwaltung , wartungsverwaltung):
     while True:
        print("\n===== SMART FACTORY =====")
        print("1. Maschinenverwaltung")
        print("2. Sensorverwaltung")
        print("3. Wartungsverwaltung")
        print("4. Störungsverwaltung")
        print("0. Beenden")

        """
         #auskommentiert wegen nicht fertige Implementierung
        print("\n--- Dringende Wartungswarnungen ---")    # erst überfälligen Maschinen danach bald fällige 
        warnungen = wartungsverwaltung.faellige_wartungen_suchen()
        for maschinen_id,pruefung in warnungen[:3]:
            print(f"Maschine {maschinen_id}:"
                  f"{pruefung['Status']}"
                  f"({pruefung['Reststunden']}h)")
         """


        auswahl = input("Auswahl: ").strip()
        if auswahl == "1":
            maschinen_menue()
        elif auswahl == "2":
            sensor_menue(sensorverwaltung,wartungsverwaltung)
        elif auswahl == "3":
            wartungs_menue(wartungsverwaltung)
        elif auswahl == "4":
            stoerungs_menue(wartungsverwaltung)    
        elif auswahl == "0":
            print("Programm beendet")
            break
        else:
            print("Ungültige Auswahl")
