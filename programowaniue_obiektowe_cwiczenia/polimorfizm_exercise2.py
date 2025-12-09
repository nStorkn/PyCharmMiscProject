# 2. Pojazdy
# Utworz klasę Samochod z nazweSamochod z metodą start().
# Utwórz klaśe Rower bez dziedziczenia z metodą start
# Napisz funkcję uruchom(pojazd), ktra wywoła start - sprawdź że działa u  obu.
#
# class Samochod:
#     def start(self):
#         print("Auto ruszyło")
#
# class Rower:
#     def start(self):
#         print("Rower ruszył")
#
# def uruchom(pojazd):
#     pojazd.start()
#
# #bez nawiasów . Rower - KLASA!!
# #nawias . Rower() - OBJEKT!!!
#
# uruchom(Rower())#
# #nie wywola tylko zwróci miejsce pamięci tej funkcji
# print(uruchom)

# 3.Polimorfizm wbudowany
# Napisz funkcję dlugosc(obj) ktora zwroci len(obj)
# Wywol;aj ją dla stringa listy i slownika
# wyniki porownaj

def dlugosc(obj):
    return len(obj)

string = "pies"
lista = ["Pies"]
slownik = {1: "Pies", 2: "Kot"}

print(dlugosc(string))
print(dlugosc(lista))
print(dlugosc(slownik))

print(f"Objekt: {slownik} jest długości: {dlugosc(slownik)}")
print(f"Objekt: {lista} jest długości: {dlugosc(lista)}")
print(f"Objekt: {string} jest długości: {dlugosc(string)}")


#zwroc - return; wypisz - print
# Funkcja len() działa polimorficznie — to znaczy, że może być wywołana na różnych typach obiektów,
# ale wynik zależy od tego, co dany typ uważa za „długość”.