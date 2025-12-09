# potegowanie (**)
# dzielenie / calkowite //(zaokragla do czesci calkowitej)
# += - tak samo można *=, /= itp.

num = 3 / 2
print(num)

num1 = 3 // 2
print(num1)

pot = 2 ** 5
print(pot)

# przypisywanie kilku zmiennych na raz

# 1. (mało wykorzystywany)
# x = 5; y = 2

#2. (częsciej wykorzystywany )
# x, y = 5, 2

#3 ta sama wartosc do kilku zmiennych na raz
# x = y = 1

# funckja type - przyjmuje dowolna zmienną i  zwraxca jej typ !obsluga wyjątkow

x = type("1")
print(x)

#boolean - True / False / None (Null) / 0
# jezeli dajemy pustą liste

#Daje fałsz np 0 albo nic nie damy w nawiasach
if [0] :
    print(1)

