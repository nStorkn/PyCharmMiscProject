#match case
#alternarywa dla pętli warunkowych gdy jest dużo przypadków
n = 5

match n:
    case 1:
        print("to jest 1")
    case 3:
        print("to jest 3")
    case 5:
        print("to jest 5")
    case _:
        print("domyslna wartosc")