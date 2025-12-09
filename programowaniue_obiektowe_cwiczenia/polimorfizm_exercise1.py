# 1.Instrumenty muzyczne
# Utwórz klasę Instrument z metodą graj().
# Stwórz klasy Gitara i Fortepian, które nadpiszą graj
# Umiesz oba instrumenty w liście i wywołaj graf w pętli

class Instrument:
    def graj(self):
        print("Dźwięk")

class Gitara(Instrument):
    def graj(self):
        print("Pą Pą")

class Fortepian(Instrument):
    def graj(self):
        print("tu tu")

instrumenty = [Gitara(), Fortepian()]

for i in instrumenty:
    i.graj()
