# wymysł - oznacza że katalog jest pakietem.
# nie są wymagane bez nich działa, ale dobrą praktyką jest robienie pakietów
# domyslny ploik uruchamiany przy instalacji pakietu

# reeksport
# import względny - nie korzystaj bo robi błędy / . -wychodzi z obecnego folderu
from .moduly import suma

#dandermetoda - metody które zaczynają się i kończą dwiema podkreśleniami (specjalne zastosowanie)
# jezeli pobierzemy z tego package wszystko (* - czego nie powinnismy uzywac) to powinna tylko ona sie
# zaimportowac
__all__ = [suma]
