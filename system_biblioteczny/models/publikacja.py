from abc import ABC, abstractmethod


class Publikacja(ABC):
    def __init__(self, tytul: str, autor: str, rok: int):
        self.tytul = tytul
        self.autor = autor
        self.rok = rok
        self.dostepnosc = True

    @abstractmethod
    def wyswietl_informacje(self) -> str:
        """ :return informacje o publikacji """
        ...

class Ksiazka(Publikacja):
    def __init__(self, tytul: str, autor: str, rok: int, liczba_stron: int):
        # self.tytul = tytul
        # self.autor = autor
        # self.rok = rok == super().__init__(tytul ,autor ,rok)
        super().__init__(tytul, autor, rok)
        self.liczba_stron = liczba_stron


    def wyswietl_informacje(self,) -> str:
        return f"Książka: {self.tytul}, {self.autor}, {self.rok}, {self.liczba_stron} "

    def __eq__(self, other):
        return self.tytul == other.tytul and self.autor == other.autor


class Czasopismo(Publikacja):
    def __init__(self, tytul: str, autor: str, rok: int, numer_czasopisma: int):
        super().__init__(tytul, autor, rok)
        self.numer_czasopisma = numer_czasopisma

    def wyswietl_informacje(self) -> str:
        return f"Czasopismo: {self.tytul}, {self.rok}, Nr: {self.numer_czasopisma} "
