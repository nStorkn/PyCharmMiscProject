#Funkcje wywoluja kawalek kodu
# : - kiedy schodzximy nizej (robimy wciecie)
from basic.check_palindrome_number_math_way import result


# def multiply(a: int, b: int) -> int:
#     return a * b
#
# print(multiply(2, 3))
#
# def divide(a: int, b: int = 1, c: int = 1) -> float: # domyslnie dla b = 1; nmozna nadpisac
#     return a / b / c
#
# # kiedy nie zmienaimy wszystkich parametrów w funkcji należy zadelarować parametr i jego wartość
# print(divide(a=4,c=5,b=5))


#wypisać imiona 3 osob
# default zawsze na końću
# def names(name1, name3, name2 = "Tomek"):
#     return name1, name2, name3
#
# name1 = "Asia"
#
# name3 = "Basia"
#
# result = names(name1, name3)
# print(result)

# Nazwenictwo
#dla paramentry prypisuje argument
#def names(name1, name3, name2 = "Tomek"):
# name1 = "Asia" - argument / wartość
# def nazwa_funkcji(parametr1, parametr2)


# def names(name1, name3, name2 = "Tomek"):

#(*) - args - przyjmujemy nieograniczona liczbę argumentów

# def dodawanie(*liczby: int) -> int:
#     result = 0
#     for i in liczby:
#         result = i + result
#     return result
#
# print(dodawanie(4,23,3))

# (**) - kwargs - kwargsy  - operujemy na słowniku (klucz: wartość);
# przez to że jest tworzoy w funkcji klucz musi być nazwa (nie str)a wartosc dowolna przypisana

# def wypisz_dane(**zawartosc):
#     for key, value in zawartosc.items():
#         print(key, value)
#
# wypisz_dane(klucz1 = "wartosc", imie  = "Maks", wiek = 3)

#pass - nie robi nic
# czasami gdy nie deklarujemy zawartosci funkcji w kodzie używamy tego
# zakładamy że funkcja będzie istnieć albo istnieje
# gdy tworzysz z kims kod i chcesz korzystac z funkcji która będzie dorobiona

# funkcje wykorzystują rekurencje (mogą wywoływać same siebie)

def silnia(value):
    if value <= 1:
        return 1
    return value * silnia(value-1)

#3 * 2 * 1
print(silnia(3))

# funkcja: lambda - jednokrotnego użytku (po co?) --> niektóre funkcje jako argumrnt przyjmują lambde;
# ma sens gdy funkcja ma jedną linijkę; sortowanie, filtrowanie, funkcje
#funkcje > lambda- debuggowani, testowanie funkcji
# w GUI bardzo wykorzystywane


number_list= [5,3,7,2]
print(sorted(number_list, key= lambda x: -x))
#funkcja sprtuje.

a = lambda z, x: z+x
print(a(3,6))











