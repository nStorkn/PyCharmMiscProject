# open - funkcja do otwierania plików
# file = open(ścieżka do pliku/ nazwa (zakłada że jesteś w tej ścieżce,
# tryb (co chcemy zrobić: odczytać, zapisać, dopisać), kodowanie znakow (PL-UTF-8))
# r - odczyt; w - zapis; a - dopis; x(exlusive creaction) - tworzy nowy plik i zwraca blad jesli plik istnieje
# w - całą treść nadpisuje - do parametru; jeśli plik nie istnieje to go tworzy


# file = open("Lorem Plik.txt","r",encoding = "UTF-8")
# file.write("Coś innego \n")
# file.write("Dopisuje a nie nadpisuje")
# file.write("Parametr X")
# print(file.read())

#r
#print(file.read(10))
# print(file.readline())
# print(file.readline())
# a = file.readlines() #zwraca wszystkie linie w formie listy
# print(a)
#trzeba zamykać pliki
# file.close()

#odrazu jak się wyjdzie z with to plik się zamyka
# with open('Lorem Plik.txt', 'r') as f:
#     for linia in f:
#         print(linia)

#nadpisuje - wyczysci i napisze
# with open('Lorem Plik.txt', 'w') as f:
#     f.writelines(['Antek\n', 'Jola\n', 'Michał\n'])

#dopisuje w istniejącym - nie wyczysci
# with open('Lorem Plik.txt', 'a') as f:
#     f.writelines(['Natalia\n','Piotr\n'])

# x - zawsze musi utworzyc nowy plik - jeśli istnieje rzuca błędem
# with open('Lorem Plik3.txt', 'x') as f:
#     f.writelines(['Natalia2x\n','Piotr2x\n'])

# odczyt + zapis
# with open('Lorem Plik.txt', 'r+') as f:
#     f.write('Zapisuje cos nowego\n')
#     f.seek(0) #przesuwa kursor 0-na początek
#     print(f.read())

#b - pozwala zapisywać pliki w formie binarnej (np obrazki)
# with open('Lorem Plik.txt', 'wb') as f:
#     f.write(b'\x48') #H
#

# wyjatek kiedy nie znajdzie pliku
try:
    with open('Loppen Plik.txt', 'r') as file:
        file.read()
except FileNotFoundError:
    print('Podany plik nie istnieje')

