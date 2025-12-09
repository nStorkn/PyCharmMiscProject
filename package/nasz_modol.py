# chcemy zaimportować moduly i funkcje
# w modulach są zazwyczaj funkcje albo atrybuty (np. pi)

import moduly

print(moduly.suma(4, 8))


#import funkcji
from moduly import suma
print(suma(8, 9))

#* - all; raczej się nie korzysta nie zawsze znamy zawartość modulu co prowadzi do błędów
from moduly import *
print(suma(8, 5))

#jesli modul ma długą nazwe/ są dwa tak samo nazwane modulu/ bo tak możemy nadać alias
import moduly as moj_import
print(moj_import.suma(1,3))

#gdy modul nie jest na tym samym poziomie musimy wskazac do niego sciezke
# od poczatku projektu

from basic.check_palindrome_number_math_way import number_is_palindrome
number_is_palindrome(63456)

#instalacja paczek z zewnątrz
#Pip
#graficznie / terminal (3 od dołu po lewej)
# trzeba wpisać pip
# intalacja - pip install xxx
#grafika - 3 od góry wyszukaj nazwę


# w terminal
#  pip freeze > requirements.txt // nazwa pliku
# zapisuje do pliku liste z zaleznosći(pakiety wraz z wersjami) projektu

# pip install -r nazwa_pliku-
# instaluje wszystkie pakiety korzystane w projekcie lub/oraz updateuje wersje

# python -m venv venv  // instalacja nowego projektu za pomocą terminala


