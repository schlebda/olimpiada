liczba = int(input())
suma = 0
while liczba != 0:
    ostatnia_cyfra = liczba % 10
    suma += ostatnia_cyfra
    liczba = liczba // 10
print(suma)