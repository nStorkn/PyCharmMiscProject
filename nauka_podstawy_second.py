# Funkcje dla listy - max(onbiekt)
# Metody - obiekt.metoda
from itertools import count

#sortowanie
#sort() - modyfikuje obiekt (rosnąco)

list = [5, 24, 65, 2, 24]

list.sort()
print(list)

#sorted() - zwraca liste (tworzy nową więc trzeba ją gdzieś przypisać, rosnąco)
list1 = sorted(list)

print(list1)

list.sort(reverse=True)
print(list)

list1 = sorted(list, reverse=True)
print(list1)


#max i min - wyciąganie wartości maksymalnej i minimalnej z listy
# jak nie użyje >2 tej funkcji to nie ma sensu przypisywać wartosc
print(max(list))
print(min(list))

#metoda: count() - ile razy dany element występuje w liście; zwraca nie modyfikuje
print(list.count(24))

#metoda: pop - usuwanie elementow; domyślnie usuwa ostatni element
list.pop()
print(list)

# met: remove - usuwanie elementów; wskazujemy co ma usunąć; usuwa tylko pierwsze wystąpienie liczby;
list.remove(24)
print(list)

#met - clear - czyści całą listę

# funkcja: del() - usuwa obiekty;

del(list1[0])
print(list1)

# zbiory  - unikalne wartości bez powtórzen
zbior = {4,8,63,21,5}

# met: add - aby dodać coś do zbioru
zbior.add(6)
print(zbior)

# met: remove - usuwa element; jeżeli sprobujesz usunac element ktorego nie ma w zbiorze zwraca błąd
# zbior.remove(10)
# met: discard -usuwa element; jeżeli sprobujesz usunac element ktorego nie ma w zbiorze nie zwraca błędu
# zbior.discard(10)

#met - clear - czyści cały zbior

# met: pop - usuwanie losowy element
zbior.pop()
print(zbior)

# fun: max i min - wyciąganie wartości maksymalnej i minimalnej
# fun: del() - usuwa obiekty;



#!! Słowniki (dictionary/map) - przekazywanie danych (dane do logowania np : login: haslo)
# trzymamy tam 1 element - {klucz: wartość}
# klucz i warość

dictionary = {"key":  67, 76: "value", 99: 76}
# wypisuje klucz
for num in dictionary :
    print(num)

print()

# wypisuje wartość
for num2 in dictionary :
    print(dictionary[num2])

print()

# !!!!met: items() - do wyciągnięcia pary ze słownika (klucz i wartość)
for key, value in dictionary.items():
    print(key, value)

print()
# met: keys() i values()
for num in dictionary.keys():
    print(num)

print()
for num in dictionary.values():
    print(num)

