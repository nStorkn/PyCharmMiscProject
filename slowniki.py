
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

