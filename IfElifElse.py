# print("Cwiczenia: ocena literowa w porownaniu do liczby")
# print()
#
# def ocena_literowa (punkty: int) -> str :
#     if punkty >= 90 :
#         return "A"
#     elif punkty >= 80 :
#         return  "B"
#     elif punkty >= 70 :
#         return  "C"
#     elif punkty >= 60 :
#         return  "D"
#     elif punkty < 60 :
#         return "F"
#
# punkty = int(input("Podaj liczbę punktów (0 - 100): "))
# ocena = ocena_literowa(punkty)
# print(f"Uzyskałeś {punkty} punktów - Twoja ocena to: {ocena}")
# print()

print("Cwiczenia BMI masy ciala")


def bmi_indicator (bodyMass: int, height: int ) -> str :
    bmiNumber = bodyMass / height * height
    if bmiNumber >= 40 :
        return "Otylosc III stopnia"
    elif bmiNumber >= 35 :
        return "Otylosc II stopnia"
    elif bmiNumber >= 30 :
        return "Otylosc I stopnia"
    elif bmiNumber >= 25 :
        return "Nadwaga"
    elif bmiNumber >= 18.5 :
        return "Prawidlowa masa ciała"
    elif bmiNumber < 18.5 :
        return "Niedowaga"

bodyMass = int(input("Wprowadz masę ciała: "))
height = int(input("Wprowadz wzrost: "))

result = bmi_indicator(bodyMass, height)
print(bmi_indicator)
print(f"Twója diagnoza: {result}")