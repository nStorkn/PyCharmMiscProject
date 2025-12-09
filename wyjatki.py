# Wyjątki
# 2 rodzaje błędów:

# syntax error - błędy składniowe
# Gdy składnia jest niezgodna z Pythonem

# print("Nie wywoła się mimo błędu")
# if 2 < 3
#     print("Dwa mniejsze od trzech")

# wyjątki
# exceptions
# program uruchamia się poprawnie ale pojawia się coś nieoczekiwanego

# print("Wywoła się mimo błędu")
# a = 2/0
# print(a)

# try exeption -
# możemy lawirować wyjątkami
# ValueError - jeżeli będzie wyjątek odnośnie dzielenia przez zero to nam nie złapie tego wyjątku
# jeżeli byłby inny błąd to zwróci printa wpisanego w except
# można wrzucać w krotki - bardziej wydajne niż listy- jak nie jest lista potrzebna (nie zmianiamy wartości)
# to używamy krotki
# dwoch wyjątków z różnych dziedziczeń nie można

# a = int(input("Podaj 1. liczbę: "))
# b = int(input("Podaj 2. liczbę: "))
# try: #zawsze się wykonuje - część kodu
#     result = a/b
#     print("Koniec")
#     # blad = b /c
# except ValueError:  #jeżeli coś jest nieprawidłowe to przechwytuje i wyświetla wyjątek
#     print("Wartość nieprawidłowa")
# except ZeroDivisionError:
#     print("Nie można dzielić przez zero")
# except Exception as e: #ważna linijka
#     print(e)
# else: #jeżeli żaden wyjątek nie zostanie złapany
#     print("działa poprawnie")
# finally: # czesto spotykane wykona zawsze na samym końcu // jak operujesz na jakis plikach wypada je zamknąć - # jeżeli w pliku coś się wywali to on się nie zamknie
#     result = 0

# wyjatki możemy sami wywołać z własnym komunikatem
#raise - jeżeli rise jest wyżej to program się kończy jeżeli go nie przechwyce (wrzucić w try)
# raise ZeroDivisionError("Nie dziel przez zero lol")

#możemy własne wyjątki tworzyć
# utworzyć klasę wyjątku

class WlasnyWyjatek(Exception):
    #__init_ - konstruktor gdy tworzysz obiekt ona się wykonuje zawsze - co zapiszesz to robi
    def __init__(self):
        #super() - wywołuje kontruktor z klasy nadrzędnej
        super().__init__("Wlasny Komunikat")
raise WlasnyWyjatek

#kiedy nie









