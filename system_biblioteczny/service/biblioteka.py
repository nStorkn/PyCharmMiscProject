from datetime import date, datetime

from system_biblioteczny.models.publikacja import Publikacja, Ksiazka
from system_biblioteczny.models.uzytkownik import Uzytkownik
from abc import ABC, abstractmethod
# Biblioteka – zarządza publikacjami i wypożyczeniami.(serwis)
# Dodawanie użytkowników, dodawania publikacji, wypożycza publikacji (ks, czas), oddawanie
# uzyj hash dla
class Biblioteka:
    def __init__(self):
        self.list_user :list[Uzytkownik] = []
        self.list_publikacji :list[Publikacja] = []
        self.wypozyczone: dict[Uzytkownik, list[Publikacja]] = {}

    def wypozycz(self, publikacja: Publikacja, uzytkownik: Uzytkownik):
        self.wypozyczone[uzytkownik].append(publikacja)


    def oddaj(self, publikacja: Publikacja, uzytkownik: Uzytkownik):
        self.wypozyczone[uzytkownik].remove(publikacja)

    def dodaj_uzytkownika(self, user):
        if user not in self.list_user:
            self.list_user.append(user)

    def dodaj_publikacje(self, publication):
        self.list_publikacji.append(publication)

    def wyszukaj_usera(self, karta):
        found_user = None

        for user in self.list_user:
            if user.numer_karty == karta:
                found_user = user

        return found_user

    def wypozyczenia(self, karta, autor, tytul):
        user = self.wyszukaj_usera(karta)

        if user is None:
            return "Nie znaleziono użytownika"

        for publication in self.list_publikacji:
            if autor == publication.autor and tytul == publication.tytul:

                if not publication.dostepnosc:
                    return "Pozycja nie jest dostępna"

                self.wypozycz(publication, user)
                publication.dostepnosc = False

                return "Publikacja została wypożyczona"


        return "Nie znaleziono publikacji"

    # czy istnieje publikacja

    def oddawanie(self, karta, autor, tytul):
       user = self.wyszukaj_usera(karta)

       if user is None:
            return "Nie znaleziono uzytkownika"

       for wypozyczona in self.wypozyczone[user]:
           if autor == wypozyczona.autor and tytul == wypozyczona.tytul:
               self.wypozyczone[user].remove(wypozyczona)
               wypozyczona.dostepnosc = True
               return "Oddano publikację"
       return "Nie ma takiej wypozyczonej"




bib1 = Biblioteka()
pub1 = Ksiazka("Tytul", "Autor", 1888,77)
u1 = Uzytkownik("Adam")
u2 = Uzytkownik("Adam")
u3 = Uzytkownik("Adamm")

print(u1)
bib1.dodaj_uzytkownika(u1)
bib1.dodaj_uzytkownika(u2)
bib1.dodaj_uzytkownika(u3)

pub1.wyswietl_informacje()

bib1.dodaj_publikacje(pub1)
print(bib1.list_publikacji)

print(bib1.wypozyczenia(u1.numer_karty,"Autor", "Tytul"))


print(bib1.list_user)
print(bib1.list_publikacji)

print(bib1.wypozyczenia(u1.numer_karty,"Autor", "Tytul"))