# csv - pliki tekstowe które przechowują dane. Są oddzielone przecinkami lub średnikami.
# Pierwszy wiersz zawsze opisowy jakie dane przechowuje np. imie,nazwisko,wiek
# Kolejne rekordy przechowywujemy po \n (kolejnym wierszu) Ala, Kowalska, 30

# CSV - Biblioteka do obsługi

import csv

#wczytywanie pliku
with open('nazwa.csv', 'r') as f:
    #OBIEKT Z BIBLIOTEKI - służy do odczytywania pliku
    reader = csv.reader(f)
    for wiersz in reader:
        print(wiersz)

#Wczyta jako słownik
with open('nazwa.csv', 'r') as g:
    reader = csv.DictReader(g)
    for wiersz in reader:
        print(wiersz['imie'], wiersz['wiek'])

#zapis jedna lista
dane = ['Imie', 'Nazwisko', 'Wiek']

with open('nazwa2.csv', 'w') as h:
    writer = csv.writer(h)
    writer.writerow(dane)

#lista list - każda kolejna lista to kolejny wiersz
dane = [['Imie', 'Nazwisko', 'Wiek'], ['Katarzyna', 'Wielka', '22'], ['Michal', 'Soltyk', '76']]

with open('nazwa3.csv', 'w') as h:
    writer = csv.writer(h)
    writer.writerows(dane)

#json
