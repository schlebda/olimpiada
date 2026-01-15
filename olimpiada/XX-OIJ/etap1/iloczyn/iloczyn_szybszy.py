N = int(input())
liczby = list(map(int,input().split()))
czy_parzyste = False
czy_podzielne_przez_3 = False
for i in liczby:
    if not czy_parzyste and i % 2 == 0:
        czy_parzyste = True
    elif not czy_podzielne_przez_3 and i % 3 == 0:
        czy_podzielne_przez_3 = True
    if czy_podzielne_przez_3 and czy_parzyste:
        break
if czy_podzielne_przez_3 and czy_parzyste:
    print('TAK')
else:
    print('NIE')