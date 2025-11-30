import csv

def osszeg_so(fajlnev="hangulat.csv"):
    osszeg = 0
    bejegyzesek = 0
    try:
        with open(fajlnev, "r", newline="", encoding="utf-8") as file:
            reader = csv.reader(file)
            for sor in reader:
                if sor:
                    osszeg += int(sor[1])
                    bejegyzesek += 1
    except FileNotFoundError:
        pass
    return osszeg, bejegyzesek

class SzamoloSo:
    def __init__(self, fajlnev="hangulat.csv"):
        self.fajlnev = fajlnev
        self.bejegyzesek = []
        self._betolt()

    def _betolt(self):
        try:
            with open(self.fajlnev, "r", newline="", encoding="utf-8") as file:
                reader = csv.reader(file)
                self.bejegyzesek = [sor for sor in reader if sor]
        except FileNotFoundError:
            self.bejegyzesek = []

    def atlag_hangulat(self):
        valid_sorok = [sor for sor in self.bejegyzesek if len(sor) > 1 and sor[1].isdigit()]
        if not valid_sorok:
            return 0
        return sum(int(sor[1]) for sor in valid_sorok) / len(valid_sorok)

    def legjobb_nap(self):
        valid_sorok = [sor for sor in self.bejegyzesek if len(sor) > 1 and sor[1].isdigit()]
        if not valid_sorok:
            return None
        return max(valid_sorok, key=lambda x: int(x[1]))

    def legrosszabb_nap(self):
        valid_sorok = [sor for sor in self.bejegyzesek if len(sor) > 1 and sor[1].isdigit()]
        if not valid_sorok:
            return None
        return min(valid_sorok, key=lambda x: int(x[1]))
