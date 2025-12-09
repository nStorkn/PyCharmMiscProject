#dunder methods - metody które zaczynają się i kończą dwoma podkreśleniami (__init__) - metody specjalne
#pozwalają żeby nasze klasy zachowywały się jak wbudowane typu (np. listy, stringi)


# dużo jest tyche metod  tj __len__; __getitem__; __setitem__; __add__; sprawdź w intenecie zobacz zadania


# wszystko co wyświetlasz jest tekstem
slownik = {"pies": 1}
print(slownik)


class Cokolwiek:
    def __init__(self,objekt1: int):
        self.objekt1 = objekt1

    #reprezentacja słowna czytelna dla użytkownika; musi być str
    def __str__(self):
        return str(self.objekt1)

    #definiuje jak zachowa się funkcja len - zwraca dłudogość
    def __len__(self):
        return len(str(self.objekt1))

ob1 = Cokolwiek(98789798)
print(ob1)

print(len(ob1))

liczba = 7
liczba1 = "7"

print(liczba1 + liczba1)

#__eq__
#