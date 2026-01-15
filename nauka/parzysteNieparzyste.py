

liczby = [1, 2, 7, 9, 8, 987, 9]
parzyste = []
nieparzyste = []
for liczba in liczby:
    if liczba % 2 == 0:
        parzyste.append(liczba)
    else:
        nieparzyste.append(liczba)
print(liczby)
print(parzyste)
print(nieparzyste)

