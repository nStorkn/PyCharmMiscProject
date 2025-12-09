#Metody instancyjne  - klasyczne - metoda z self
#Metody klasowe  - nie korzystają z self -



class Samochod:
    #konstruktor - wywoluje się kiedy tworzy dany obiekt #Metoda instancyjna
    def __init__(self, marka, model, kolor):
        #atrybut - wartość w momencie tworzenia
        #.self do tegoi obiektu dla atrybutu wpisujemy jakąś zawartość
        #.self odnosi się do wnętrza klasy (można odwołać się do wszystkiego co zdefiniowałam w klasie
        # np, jedz, zatrzymaj)

        self.marka = marka
        self.model = model
        self.kolor = kolor
        self.predkosc = 0

        print("Kiedy się pokaże?")

#Metoda intancyjna
    def jedz(self, kmh):
        self.predkosc = kmh
        print(f"Samochod o {self.marka} jedzie z {self.predkosc} prędkością na godzine")

    # Metoda intancyjna
    def zatrzymaj(self):
        self.predkosc = 0
        print("Samochód się zatrzymał")

    # #dekorator
    @classmethod
    #metoda klasowa
    def utworz_niebieski_samochod(cls, marka, model):
       # Samochod
       return cls(marka, model, "niebieski")



# auto1 = Samochod.utworz_niebieski_samochod("Opel", "Corsa")
# print(auto1.kolor)
#
# auto2 = Samochod("Opel", "Corsa", "Niebieski")
# print(auto2.kolor)

def cokolwiek(a):
    return a

cokolwiek(3)



