from kivi_paperi_sakset import KiviPaperiSaksetTekoaly
from tekoaly_parannettu import TekoalyParannettu


class KPSParempiTekoaly(KiviPaperiSaksetTekoaly):
    def __init__(self):
        super().__init__(TekoalyParannettu(10))