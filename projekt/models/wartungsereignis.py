from enum import Enum
from models import validierung
class Schweregrad(Enum):
    NIEDRIG = "niedrig"
    MITTEL = "mittel"
    HOCH = "hoch"
    KRITISCH = "kritisch"


class Ereignisart(Enum):
    STOERUNG="stoerung"
    WARTUNG="wartung"

class Wartungsereignis:   
    def __init__(self,maschinen_id,zeitstempel,betriebsstunden,
                 vorfall_typ,schweregrad,techniker_notizen,ereignisart):
        self.maschinen_id = validierung.pruefe_maschinen_id(maschinen_id)

        zeitstempel = validierung.konvertiere_zeitstempel(zeitstempel)   #diese Methode soll in andere Schicht geschrieben
        self.zeitstempel = validierung.pruefe_zeitstempel(zeitstempel)           # Zeitpunkt des Ereignisses

        self.betriebsstunden= validierung.pruefe_nicht_negative_zahl(betriebsstunden,"Betriebsstunden")

        self.ereignisart = self.pruefe_ereignisart(ereignisart)
        
        self.vorfall_typ= validierung.pruefe_vorfall(vorfall_typ)                                   # oder Stoerungsart?  z.B. "Tool Wear Failure", "Routine Check"
       
        self.schweregrad= self.pruefe_schweregrad(schweregrad,self.ereignisart)            # "low", "medium", "high", "critical"
        
        self.techniker_notizen = validierung.pruefe_techniker_notizen(techniker_notizen)

       

    @staticmethod
    def pruefe_schweregrad(schweregrad,ereignisart):
        if ereignisart== Ereignisart.STOERUNG:
           if not isinstance(schweregrad,Schweregrad): 
              raise TypeError("Störung braucht einen Schweregrad")
        elif ereignisart == Ereignisart.WARTUNG:
            if schweregrad is not None:
                raise ValueError("Wartung braucht keinen Schweregrad")
        else:
            raise ValueError("Ungültige Ereignisart")       
        return schweregrad


    @staticmethod
    def pruefe_ereignisart(ereignisart):
        if not isinstance(ereignisart,Ereignisart):
            raise TypeError("Ungültige Ereignisart")
        return ereignisart

    def __str__(self):
        if self.ereignisart == Ereignisart.WARTUNG:
            titel = "Abgeschlossene Wartung"
        else:
            titel = "Störung"
        ausgabe = (f"\n--- {titel} ---\n"
            f"Maschine: {self.maschinen_id}\n"
            f"Zeitstempel: {self.zeitstempel:%d.%m.%Y %H:%M}\n"
            f"Betriebsstunden: {self.betriebsstunden} h\n"
            f"Vorfalltyp: {self.vorfall_typ}\n" )
        if self.ereignisart == Ereignisart.STOERUNG:
            ausgabe += f"Schweregrad: {self.schweregrad.name.capitalize()}\n"
        ausgabe += f"Technikernotizen: {self.techniker_notizen}"
        return ausgabe
    
    def to_dict(self):
        return{
        "maschinen_id":self.maschinen_id  ,            
        "zeitstempel":self.zeitstempel.isoformat() ,          
        "betriebsstunden":self.betriebsstunden ,   
        "vorfall_typ":self.vorfall_typ,       
        "schweregrad":(self.schweregrad.value if self.schweregrad.value is not None else None) ,
        "techniker_notizen":self.techniker_notizen,
        "ereignisart":self.ereignisart.value
        }