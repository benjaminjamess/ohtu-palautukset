from kivi_paperi_sakset import KiviPaperiSaksetTekoaly
from tekoaly import Tekoaly


class KPSTekoaly(KiviPaperiSaksetTekoaly):
    def __init__(self):
        super().__init__(Tekoaly())