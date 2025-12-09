# Atrybuty instancyjne - definiujemy w kontruktorze (__init__) dane są unikalne dla każdego obiektu
# Atrybuty klasowe - dane wspólne dla wszystkich obiektów (nie trzeba pisać w selfach)

class Samochod:
    #atryb.klasowy
    kola = 4

    def __init__(self, kolor):
        self.kolor = kolor


auto1 = Samochod(kolor="niebieski")

# __dict__ - pokazuje ltóry atrybut jest klasy a który instancyjny
print(Samochod.__dict__)
print(auto1.__dict__)

#Atrunyt koła auto 1 - jest atrybutem instancyjnym - nie zmienia się dla klasy a dla wskazanego obiektu
auto1.kola = 3
