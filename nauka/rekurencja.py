def odliczanie(liczba):
    # Wypisujemy aktualną liczbę
    print(liczba)

    # WAŻNE! Warunek stopu - bez tego funkcja będzie działać w nieskończoność!
    if liczba == 0:
        print("Start!")
        return  # Kończymy funkcję

    # Funkcja wywołuje samą siebie z liczbą o 1 mniejszą
    odliczanie(liczba - 1)


# Wywołajmy funkcję
# odliczanie(5)


def rysuj_schody(wysokosc):
    # Warunek stopu
    if wysokosc == 0:
        return

    # Rysujemy jeden stopień
    print("#" * wysokosc)

    # Rysujemy mniejsze schody
    rysuj_schody(wysokosc - 1)


# Narysujmy schody
# rysuj_schody(5)


def piramida(wysokosc):
    # Warunek stopu
    if wysokosc == 0:
        return

    # Rysujemy górną część (przed rekurencją)
    print("*" * wysokosc)

    # Wywołujemy rekurencję
    piramida(wysokosc - 1)

    # Rysujemy dolną część (po rekurencji)
    print("*" * wysokosc)


# Spróbujmy
# piramida(3)

'ZADANIA'

# Zadanie 1.2: Napisz funkcję rekurencyjną potega(liczba, wykladnik), która obliczy potęgę liczby:

def potega(liczba, wykladnik):
    if wykladnik == 0:
        return 1
    return liczba * potega(liczba, wykladnik-1)

# print(potega(2,3))

# Zadanie 2.1: Napisz funkcję rekurencyjną silnia(n), która obliczy silnię liczby:

def silnia(n):
    if n == 1:
        return 1
    return n * silnia(n-1)

print(silnia(5))
