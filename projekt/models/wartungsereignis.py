from enum import Enum
from models import validierung
class Schweregrad(Enum):
    NIEDRIG = "niedrig"
    MITTEL = "mittel"
    HOCH = "hoch"
    KRITISCH = "kritisch"

class Wartungsereignis:   
    def __init__(self,maschinen_id,zeitstempel,betriebsstunden,
                 vorfall_typ,schweregrad,techniker_notizen):
        self.maschinen_id = validierung.pruefe_maschinen_id(maschinen_id)

        zeitstempel = validierung.konvertiere_zeitstempel(zeitstempel)   #diese Methode soll in andere Schicht geschrieben
        self.zeitstempel = validierung.pruefe_zeitstempel(zeitstempel)           # Zeitpunkt des Ereignisses

        self.betriebsstunden= validierung.pruefe_nicht_negative_zahl(betriebsstunden,"Betriebsstunden")
        
        self.vorfall_typ= validierung.pruefe_vorfall(vorfall_typ)                                   # oder Stoerungsart?  z.B. "Tool Wear Failure", "Routine Check"
       
        self.schweregrad= self.pruefe_schweregrad(schweregrad)            # "low", "medium", "high", "critical"
        
        self.techniker_notizen = validierung.pruefe_techniker_notizen(techniker_notizen)

        
        

    @staticmethod
    def pruefe_schweregrad(schweregrad):
       # schweregrad = schweregrad.lower().strip()
    
        if not isinstance(schweregrad,Schweregrad):         #umwandlung von string zu Schweregrad wird danach im main geschrieben
            raise TypeError("Ungültiger Schweregrad.Schreib eines dieser Wörter : niedrig,mittel,hoch,kritisch")
        return schweregrad

    
    def to_dict(self):
        return{
        "maschinen_id":self.maschinen_id  ,            
        "zeitstempel":self.zeitstempel.isoformat() ,          
        "betriebsstunden":self.betriebsstunden ,   
        "vorfall_typ":self.vorfall_typ,       
        "schweregrad":self.schweregrad.value  ,          
        "techniker_notizen":self.techniker_notizen
   
        }