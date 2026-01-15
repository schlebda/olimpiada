N = int(input())
talie = []
for i in range(N):
    talie.append(input())
wyniki = []
for talia in talie:
    suma = ascounter = 0
    for karta in talia:
        if karta.isdigit():
            suma += int(karta)
        elif karta != 'A':
            suma += 10
        else:
            ascounter += 1
    for a in range(ascounter):
        if suma > 10:
            suma += 1
        elif suma <= 10:
            if suma + 11 + ascounter - 1 > 21:
                suma += 1
            else:
                suma += 11
    wyniki.append(suma)
najwyzszy_wynik = 0
for i in range(len(wyniki)):
    if 21 >= wyniki[i] > najwyzszy_wynik:
        najwyzszy_wynik = wyniki[i]
numery_graczy = []
max_counter = 0
for i in range(len(wyniki)):
    if wyniki[i] == najwyzszy_wynik:
        numery_graczy.append(str(i+1))
        max_counter += 1
print(max_counter)
print(' '.join(numery_graczy))