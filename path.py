import os
from pathlib import Path

#Sciezki
# \ - Windows
# / - IOS

#stara metoda - aby dzialalo na kazdym urzadzeniu
#bibliotek os

# sciezka = os.path.join('package', 'Lorem Plik3.txt')
# print(os.path.exists(sciezka))
# print(sciezka)

#nowa metoda
#biblioteka pathlib

#Path
sciezka = Path('package') / 'Lorem Plik3.txt'
print(sciezka.name) #wyciaga nazwe pliku
print(sciezka.suffix) #wyciaga nazwe rozszerzenia . - np. explorator windowsa - możesz przesłać tylko pdf