# Enkapsulacja / hermatyzacja - zamykanie danych wewnątrz obiektu, której celem jest kontrola dostępu
# aby użytkownik klas nie mógł zepsuj jej wewnętrzego stanu. Dzięki temu klasa sama
# decyduje jak dane mogą być zmieniane lub odczytywane
# nie odwołać się do metody która jest wewnętrznie potrzebna a niekoniecznie na zewnątrz




# public (wszędzie) - jak dotychczas;
# chronione (wewnątrz danej klasy, dziedziczące) na początku nazwy podkreślenie (_nazwa);
# prywatne (tylko wewnątrz klasy) odnaczamy dwoma podłogami na poczatku klasy (__nazwa)

# fn + shift +f6 - zmiana nazwy wszędzie
# option + command + l - formatowanie tesktu

class KontoBankowe:
    def __init__(self, numer, wlasciciel, saldo: int = 0):

        self.number = numer
        self.wlasciciel = wlasciciel
        self.__saldo = saldo

    # self odnosi się do konretnego obiektu w którym jestem

    def wplac(self, wplacone_pieniadze):
        ilosc = wplacone_pieniadze
        self.__saldo = self.__saldo + wplacone_pieniadze
        print(f"Ilośc wpłaconych pieniędzy: {ilosc}. \nTwoje saldo: {self.__saldo}")
        print()

    def wyplac(self, wyplacone_pieniadze):

        ilosc_wyplaty = int(wyplacone_pieniadze)
        if ilosc_wyplaty < self.__saldo:
            self.__saldo = int(self.__saldo) - int(ilosc_wyplaty)
            print(f"Ilość wypłaconej kwoty: {ilosc_wyplaty}. \nTwoje saldo: {self.__saldo}")
            print()
        else:
            print("Nie masz śrdków na koncie")

    def wyswietl(self):
        stan_konta = self.__saldo
        print(f"Twój stan konta to {stan_konta}")


# konto1 = KontoBankowe(1000, "Jan Nowak", 2180)
# konto1.wyswietl()

# Utrudnia dostęp ale nie uniemożliwia jak to w innych klasach !! Zła praktyka!!
# print(konto1._KontoBankowe__saldo)

# Nie można wyprintować __saldo (prywatne) można publiczne
# print(konto1.__saldo)

# getter - nazwa własna - służy do pobierania (gettownia)
# setter - nazwa własna - służy do przypisania wartości (setterowania)

class Konto:
    def __init__(self, saldo: int = 0):
        self.__saldo = saldo

    # odczytuje wartość i zwraca
    def getter(self):
        return self.__saldo

    # zmiania wartość
    def setter(self, nowe_saldo):
        if nowe_saldo < 0:
            print("Saldo nie może być ujemne")
        else:
            self.__saldo = nowe_saldo


konto1 = Konto()
konto1.setter(1700)
print(konto1.getter())


# ale czemu nie jest publiczne? saldo
# skoro mamy metode do tego możemy sprawdzić dane przed daniem dostępu dla użytkownika

class Konto:
    def __init__(self, saldo: int = 0):
        self.__saldo = saldo

    # dekorator - pozwala korzystać z metody tak jakby była atrubutem (jest getterem)
    # po co ci? coś może zrobić na tej właściwośći
    # pod danym dekoratorem możesz zrobić bawrdziej złożone wykonania danego zadania
    # wywołanie jakiś istrukcji które gddzieś indziej są zdefiniowane, trzeba go zaimportować

    @property  # def get(self): odczytuje wartość i zwraca - dokładnie to samo bardziej profesjonie
    def saldo(self):
        return self.__saldo

    # zmiania wartość
    @saldo.setter  # def set(self, nowe_saldo):
    def saldo(self, nowe_saldo):
        if nowe_saldo < 0:
            print("Saldo nie może być ujemne")
        else:
            self.__saldo = nowe_saldo


konto1 = Konto()
print("Setter")
konto1.saldo = 4000

print(konto1.saldo)

# Zwróć uwagę że nie masz dostępu z zzwenątrz do saldo
