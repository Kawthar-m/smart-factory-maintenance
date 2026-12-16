from models.sensormessung import Sensormessung
from models.wartungsereignis import Wartungsereignis,Schweregrad
from verwaltung.maschinen_verwaltung import Maschinenverwaltung
from verwaltung.sensor_verwaltung import Sensorverwaltung
from verwaltung.wartungs_verwaltung import Wartungsverwaltung
from ui.cli import starte_cli

def main():
      maschinenverwaltung = Maschinenverwaltung()
      sensorverwaltung = Sensorverwaltung(maschinenverwaltung)
      wartungsverwaltung = Wartungsverwaltung(sensorverwaltung, maschinenverwaltung)

      starte_cli(maschinenverwaltung, sensorverwaltung, wartungsverwaltung)
    
if __name__ == "__main__":
      main()
