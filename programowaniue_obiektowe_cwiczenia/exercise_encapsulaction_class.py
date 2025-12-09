# 1. Osoba
# Stwórz klasę Osoba z prywatnym atrybutem __wiek.
# Dodaj getter i setter @propertty, gdzie setter nie pozwoli na ujemny wynik.
# 2. Produkt
# Klasa produkt z prywatnym atrybutem __cena
# setter ma odrzucać cenę 0 i wartości ujemne.
# Utwórz kilka produktów i spróbuj przypisać błędnę ceny.
# 3. Sampchod
# Klasa samochod z prywatnym atrybutem predkosc
# setter pozwala tylko na wartości z zakresu 0-240.
# napisz metodę jedz() ustawijącą predkość - sprawdz że działa poprawnie.

class Osoba():
    def __init__(self, wiek: int = 0):
        self.__wiek = wiek

    @property
    def wiek(self):
        return self.__wiek
       # print(f"Wiek wprowadzonego użytkownika to {self.__wiek}")

    @wiek.setter
    def wiek(self, wiek_dobry):
        if wiek_dobry < 0:
            print("Wiek nie może być liczbą ujemną.")
        else:
            self.__wiek = wiek_dobry

class Produkt:

    def __init__(self,cena):
        self.__cena = cena

    @property
    def cena(self):
        return self.__cena

    @cena.setter
    def cena(self, poprawna_cena):
        if poprawna_cena <= 0:
            print("Cena nie może być liczbą ujemną bądź zerem.")
        else:
            self.__cena = poprawna_cena

class Samochod:
    def __init__(self, predkosc):
        self.__predkosc = predkosc

    @property
    def predkosc(self):
        return self.__predkosc

    @predkosc.setter
    def predkosc(self, poprawna_predkosc):
        if 0 < poprawna_predkosc <= 240:
            self.__predkosc = poprawna_predkosc
            print(f"Twoja predkosc {self.__predkosc2}")
        else:
            print("Predkość jest niepoprawna (musi być 0-240)")

    def jedz(self, poprawna_predkosc_jedz):
        self.__predkosc = poprawna_predkosc_jedz
        print(f"Twoja predkosc to {self.__predkosc}")


osoba1 = Osoba()
# uzywam setter i getter dlatego wywola się bez printa
osoba1.wiek = -5

#
# cena1 = Produkt(-12)
# cena1.cena = -11
# print(cena1.cena)
#
auto1 = Samochod(0)
auto1.predkosc = 45
auto1.jedz(44444)
