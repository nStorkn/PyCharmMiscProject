# 3 rodzaje modułów - wbudowane, same co tworzymy, zewnętrzne.

# moduł - math - zawiera moduły matematyczne; możemy się odwołać
import math
pi = math.pi
pierwiastek = math.sqrt(64)
print(pi)
print(pierwiastek)

def suma(a: int, b: int ) -> int:
    return a + b