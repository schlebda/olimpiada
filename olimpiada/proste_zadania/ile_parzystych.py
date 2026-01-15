liczba = int(input())
counter = 0
while liczba > 0:
    ostatnia_cyfra = liczba % 10
    if ostatnia_cyfra % 2 == 0:
        counter += 1
    liczba //= 10
print(counter)