# Cwiczenia i metody opeartory specjalne

# 1. Konto bankowe
# Dodaj do klasy Konto metodę __str__, która ładnie wypiszę numer i saldo
# Dodaj __eq__, które uzna dwa konta za równe, jeśli mają takie samo saldo

class KontoBankowe:
    def __init__(self, numer: int, saldo: int):
        self.number = numer
        self.saldo = saldo

    #Print zwraca non
    def __str__(self):
         return str(f"Numer konta to {self.number}\nNumer konta to {self.saldo}")

    #definiuje co ten znak ma zrobić
    def __eq__(self, other):
         return self.saldo == other.saldo


konto1 = KontoBankowe(129394333, 3000)
konto2 = KontoBankowe(73663787, 3000)

print(10==10)
print(konto1 == konto2)
print(konto1)


# 2. Wektor 2D
# Dodaj do klasy Wektor metodę __sub__ (operator -) i __mul__ (operator * - mnożenie przez lcizbę)

class Wektor:
    def __init__(self, x, y):
        self.x = x
        self.y = y

    def __str__(self):
        return f"Wektor({self.x}, {self.y})"
    # jak mają się zachować obiekty
    def __sub__(self, inne):
        return Wektor(self.x - inne.x, self.y - inne.y)

    def __mul__(self, inne):
        return Wektor(self.x * inne.x, self.y * inne.y)

wektor1 = Wektor(4,7)
wektor2 = Wektor(6,9)
wektor3 = Wektor(3,5)

result  = wektor1 - wektor3

print(result)

# 3.Biblioteka
# Klasa Biblioteka przechowuje listę książkę.
# Dodaj __len__ aby len(biblioteka) zwracało liczbę książek
# Dodaj __getitem__, aby można było uzyskać książkę oi indeksie

class Biblioteka:
    def __init__(self, ksiazki=None):
        self.ksiazki = []

    def dodaj_ksiazke(self, tytul):
        self.ksiazki.append(tytul)

    def __len__(self):
        return len(self.ksiazki)

    def __getitem__(self, index):
        return self.ksiazki[index]


biblioteka = Biblioteka()
biblioteka.dodaj_ksiazke("Lalka")
biblioteka.dodaj_ksiazke("Pan Tadeusz")

print(len(biblioteka))
print(biblioteka[1])