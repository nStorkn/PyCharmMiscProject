# Abstrakcja - skupia się na istotnych cechach a pomijać szczegóły
# Tworzymy klasy które definiuja interface ale nie dostarczają implementacji
# (tworzymy klasy bez inicjalizacji; wiemy co obiekt powinien robić ale nie narzucamy co ma robić)
from abc import ABC, abstractmethod
from typing import Iterable


#Wymusza wspólny interface dla wszystkich klas potomnych
#Interface
class Pojazd(ABC):
    @abstractmethod
    def jedz(self):
        ...

    @abstractmethod
    def zatrzymaj(self):
        pass

# ob1 = Pojazd()
class Samochod(Pojazd):
    def jedz(self):
        print("Samochód: Jadę!")
    def zatrzymaj(self):
        print("Samochód: Stoję!")

class Rower(Pojazd):
    def jedz(self):
        print("Rower: Jadę!")
    def zatrzymaj(self):
        print("Rower: Stoję!")

class Deskorolka(Pojazd):
    def jedz(self):
        print("Deska Jadę!")


for pojazd in [Rower(), Samochod()]:
    pojazd.jedz()
    pojazd.zatrzymaj()


#Klasa abtracyjna !nie jest interfacem
#Klasa abstrakcujna zawiera metody abstrakcyjne i zwykle - interface tyko metody abstrakcyjne

class Zwierze(ABC):
    @abstractmethod
    def wydaj_dzwiek(self):
        ...

    def oddychaj(self):
        print("Oddycham powietrzem")


#sprawdzamy czy klasa dziedziczy po drugiej klasie
print(issubclass(list, Iterable))
print(issubclass(Pojazd, ABC))

#sprawdzamy obiekt dziedziczy po klasie
print(isinstance([1, 2], Iterable))

