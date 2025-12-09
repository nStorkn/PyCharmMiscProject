#polimorfizm w programowaniu oznacza że ta sama metoda może istnieć w różnych klasach i działać inaczej
# w zależności od tego który obiekt jej używa.


class Zwierze:
    def dzwiek(self):
        print("?????")

class Pies(Zwierze):
    def dzwiek(self):
        print("Hau!")

class Kot(Zwierze):
    def dzwiek(self):
        print("Miau!")

#duck typing - ta sama metoda bez dziedziczenia
#super() by w kontruktorze wywołać konstruktor z klasy nadrzędnej (z tej której dziedziczymy)
class Samochod:
    def dzwiek(self):
        print("Łututu!")

class Mercedes(Samochod):
    def dzwiek(self):
        super().dzwiek()
        print("Mercedes")

zw = [Pies(), Kot(), Samochod(), Mercedes()]

for i in zw:
    i.dzwiek()

