#Obiekty - połączenie danych których przetrzymują (atrybutów) i zachowań (metod)

#Atrybut - zmienne, które należy do danego obiektu (klasy)
#Metoda - funkcja, które należy do danego obiektu (klasy)

#Klasa - szablon (przepis) wg którego powstają dane obiekty [Ekstraklasa: własny typ danych]
#Obiekt - konkretny egzemplarz tej klasy

# poprzez tworzenie obiektów tej klasy możemy

#Konstruktor - specjalna metoda która wywołuje się w momencie tworzenia obiektu

class Samochod:
    #konstruktor
    def __init__(self, marka, model, kolor):
        #atrybut - wartość w momencie tworzenia
        #.self do tegoi obiektu dla atrybutu wpisujemy jakąś zawartość
        #.self odnosi się do wnętrza klasy (można odwołać się do wszystkiego co zdefiniowałam w klasie
        # np, jedz, zatrzymaj)

        self.marka = marka
        self.model = model
        self.kolor = kolor
        self.predkosc = 0

    def jedz(self, kmh):
        self.predkosc = kmh
        print(f"Samochod o {self.marka} jedzie z {self.predkosc} prędkością na godzine")

    def zatrzymaj(self):
        self.predkosc = 0
        print("Samochód się zatrzymał")


#obiekty
auto1 = Samochod("Opel", "Astra", "Niebieska")
auto2 = Samochod("Ford", "Fiesta", "Biały")

#nadałam atrybut / właściwość dla obiektów
auto1.jedz(60)
auto2.jedz(120)

auto1.zatrzymaj()

