# print("Cwiczenie: Pole i obowd trojkata")
# print()
#
# a = int(input("Podaj bok a "))
# b = int(input("Podaj bok b "))
#
# pole = a * b
# obwod = 2*a + 2*b
#
# print("Pole wynosi: ", pole)
# print("Obwod wynosi: ", obwod)
#
# print()

#formatowanie stringa
#rzutowanie liczbe na tekst
# typ(wartość) int(string) --> rzutowanie

# \ - znak specjalny, escape - sluzy do robienia specjalnych rzeczy w stringach (\n - nastepna linijka )

# num = 4
#
# string = f"Cokolwiek {num} {num}"
# string2 = "Cokolwiek " + str(num) + " " + str(num)
# string3 = "Ksiażka \n Ksztalt zycia"
# string4 = "Ksiażka \"Ksztalt zycia\" "
# string5 = """Ksiażka
# Ksztalt zycia"""
# string6 = "Cokolwiek"
#
#
# print(string)
# print(string2)
# print(string3)
# print(string4)
# print(string5)
# print(string6[-2]) #[0] - 1. -1 [ostatni]
# print(string6[2: ]) # jezeli nic nie wpisze to dojdzie do ostatniego elementu
# print(string6[ : -1])


# petle
# for nazwa in range (1, 10) : # 1- 9 - ostatnia nie jest uwzględniana

# for nazwa in range (10) : # od 0 - 10

# for nazwa in range (1, 10, 2) : # (i , i < 10, i + 2)
#     print(nazwa)



# warunek logiczny operatory (or, and, not)

# x = 10
#
# if x < 10 or x > 15:
#     print("Tak")


# listy
# sprawdzic czy element jest w liscie
# analogia w stringu itp

if 5 in [5,3,1,2] :
    print("Jest")
else :
    print("Nie jest")

#len - sprawdza dlugosc
list = [3, 6,7,8,9]
lenght = len(list)
print(lenght)

# append - dodaje element na koncu listy

list.append(10)
print(list)
print()

for i in list :
    print(i, i, sep= " ",end= "")

print()
# rozszerza liste o inną liste // lista w liscie
list.extend([4,3,2,5])
print(list)

#insert - wstaw element w wybrane miejsce
print()
list.insert(2, 4)
print(list)

#index - wpisujemy co chcemy znalezc --> wypisuje pierwszy indeks jaki napotka z ta wartoscia
indexowanie = list.index(4)
print(indexowanie)





# ** - potęgowanie
# // - dzielenie całkowite / - dzielenie regularne
# metody przypisywania
#1 - nieużywany
# x = 5; y = 2
#2 - używany
# x, y = 5, 2
# 3 - kilka zminnych ta sama wartość
# x = y = 1

# metoda type - type(zmienna) oddaje typ zmiennej
# type1 = type(string5)
# print(type1)




# print("Cwiczenie: Czy liczba jest parzysta")
# print()
#
# n = int(input("Podaj liczbe: "))
#
# if n % 2 == 0 :
#     print("Liczba jest parzysta")
# else :
#     print("Liczba jest nieparzysta")
#
# print()

