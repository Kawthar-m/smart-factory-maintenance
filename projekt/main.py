from models.sensormessung import Sensormessung
from models.wartungsereignis import Wartungsereignis,Schweregrad
from verwaltung.sensor_verwaltung import Sensorverwaltung
from verwaltung.wartungs_verwaltung import Wartungsverwaltung
from ui.cli import starte_cli

def main():
      sensorverwaltung = Sensorverwaltung()
      wartungsverwaltung = Wartungsverwaltung(sensorverwaltung)

      starte_cli(sensorverwaltung,wartungsverwaltung)
    
if __name__ == "__main__":
      main()
