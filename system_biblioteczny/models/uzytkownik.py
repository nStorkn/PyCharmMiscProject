import uuid

from system_biblioteczny.models.publikacja import Publikacja
# Publikacja – klasa bazowa (abstrakcyjna).
# Podklasy: Ksiazka, Czasopismo. (model)
# Uzytkownik – klasa reprezentująca czytelnika.(model)
# Biblioteka – zarządza publikacjami i wypożyczeniami.(serwis)
# Dodawanie użytkowników, dodawania publikacji, wypożyczania publikacji (ks, czas), oddawanie
class Uzytkownik:
    def __init__(self, imie: str):
        self.imie = imie
        #uuid - generuje ciąg znaków - przydatny do tworzenia logów
        self.numer_karty = str(uuid.uuid1())

    #publikacja obiekt z klasy Publikacja


    def __eq__(self, other):
        return self.numer_karty == other.numer_karty

    def __str__(self):
        return self.numer_karty
    def __hash__(self):
        return hash(self.numer_karty)







