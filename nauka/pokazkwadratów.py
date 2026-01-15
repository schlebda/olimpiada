# Napisz funkcję pokaz_kwadraty(liczba), która wyświetla kwadraty liczb od 1 do podanej liczby.
# Na przykład dla liczba=4 powinno wyświetlić: 1×1=1, 2×2=4, 3×3=9, 4×4=16.

def pokazKwadraty(liczba):
    print('oto kwadraty liczb:')
    for i in range(1,liczba + 1):
        print(f'{i} x {i}={i*i}')
