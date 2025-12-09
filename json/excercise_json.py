import json

#json - do przetrzymywania dannych (testowych). Najczęściej przy testach API

#zawsze zaczyna i kończy się klamrami ({})
# 'r'	Odczyt	Otwiera plik tylko do odczytu
# 'w'	Zapis	Nadpisuje plik
# 'a'	Dopisywanie	Dodaje dane na końcu
# 'rb'	Odczyt binarny	np. obrazy, PDF
# 'wb'	Zapis binarny	zapis plików binarnych
#wczytywanie


with open('nazwa.json', 'r') as f:
    dane = json.load(f)

print(dane)

#wrzuca w plik - dumb (co wrzucamy, do czego wrzucamy, ile spacji(zwykle się daje 4))
slownik = {"Ulica": "Mickiewicza", "Miasto": "Warszawa", "Nr Domu": 2}
with open('nazwa2.json', 'w') as f:
    json.dump(slownik, f,indent=4)

#zamienia słownik w postaci stringa na słownik
#często się przydaje - przy api jak nam zwraca w formie tekstu zamiast json

slownik2 = '{"Ulica": "Mickiewicza", "Miasto": "Warszawa", "Nr Domu": 2}'

skonwertowane_dane = json.loads(slownik2)
print(skonwertowane_dane['Ulica'])