from funkcje import multiply

print("Hello World!")

if 4 < 5 :
    print("4 jest mniejsze od 5")
else :
    print("cośtam")


if 2 > 3 :
    print("dwa jest cos tam")
elif 3 > 2 :
    print("prawda")

ziemniak = "bulwa"
ziemniak = 4

print(ziemniak)

#listy - mozna zmieniac zawartosc
warzywa = ["pomidor", "pietruszka", 6, 3.5]
print(warzywa[0])

print()

#map / słowniki - trzymają pary obiektów  (trzymają klucz i wartość) - można zmienaic zawartosc

slownik = {"Kształt życia": 10} #klucz wartosc
slownik2 = {"Jaś i małgosia": 15}
print(slownik["Kształt życia"])

#zbiór // trzymają unikalne wartosci - mozna zmienaic ale nie odwolywac sie do indeksow

zbior = {"Ewa", 2, "Niebieski", 6.5}
print(zbior)

#krotki - lista, której nie da się edytować // raz stworzone pozostaje takie samo // ustawiasz i ma zsoatc ddo konca
krotki = ("Marek",)
krotki2 = ("Marek", "Asia", 6)


print(krotki)
print()


# while
# n = 0
# while n < 3 :
#     print(n)
#     n += 1
#     if(n == 2):
#         break



# break - przerywa pętle
# continue - pętla się nie


#
# n = 0
# while n < 3 :
#     print(n)
#
#     print(n)
#     n += 1



#for

for warzywo in warzywa:
    print(warzywo)

print()
#wyrazenia listowne - mozna tworzyc liste przy uzyciu petli w "jednej linijce"

liczby = [n for n in range(5)]
print(liczby)

# funkcje


print(multiply(3, 5))