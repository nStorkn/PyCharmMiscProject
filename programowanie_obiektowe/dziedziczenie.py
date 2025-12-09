# Możliwość dziedziczenia - teorzenia nowych klas na podstwie już istniejących
from symtable import Class


# Nowa Klasa (klasa potomna) dziedziczy atrybuty i metody klasy bazowej; może dodawać własne i
# nadpisywać istniejące


class Zwierze:

    def __init__(self, imie):
        self.imie = imie

    def przedstaw_sie(self):
        print(f"Nazwyam się {self.imie}")


#jeżeli chcemy aby klasa potomna dziedziczyła po bazowej musimy po nazwie w okrągłych nawiasach dać nazwę bazową
class Pies(Zwierze):
    def szczekaj(self):
        print("Hau! Hau!")

class Kot(Zwierze):
    def zamiałcz(self):
        print("Miau! Miau!")


pies1 = Pies("Burek")
kot1 = Kot("Filemon")


pies1.przedstaw_sie()
kot1.przedstaw_sie()

pies1.szczekaj()
kot1.zamiałcz()


class Pracownik:
    def __init__(self, imie, stanowisko):
        self.imie = imie
        self.stanowisko = stanowisko


class Kierownik(Pracownik):
    def __init__(self, imie, stanowisko, zespol):

        #super - odwołuje się do klasy po której dziedziczymy
        # zwraca nadklase (Pracownika) wywołujemy metodę (w tym przypadku __init__)
        super().__init__(imie, stanowisko)

        self.zespol = zespol

pracownik1 = Pracownik("Marek", "Operator wózka widłowego")
kierownik1 = Kierownik("Dawid", "Kierownik", "Magazynierzy")


#Nadpisuwanie metod
#Polimorfizm - różne klasy potomnę mogą mięć tą samą metodę ale różne implementacje
#Nadpisaliśmy metodę w porównaniu do przykładuy wcześniejszego
class Zwierze:
    def wydaj_dzwiek(self):
        print("Nieznany dźwięk")


class Pies(Zwierze):
    def wydaj_dzwiek(self):
        print("Hau2 !")

class Kot(Zwierze):
    def wydaj_dzwiek(self):
        print("Miau2 !")

kot1 = Kot()
pies1 = Pies()

kot1.wydaj_dzwiek()
pies1.wydaj_dzwiek()

#Możliwosc sprawdzania czy obiekt nalezy do jakiejs klasy (isinstance)

#Instacje klasy == Obiety
#Inicjalizacja obiektu == Stworzenie obiektu

#Sprawdzenie czy kot1 jest kotem

print(isinstance(kot1, Kot))
print(isinstance(pies1, Zwierze))

#Dziedziczenie wielokrotne - można dziedziczyć po wielu klasach


