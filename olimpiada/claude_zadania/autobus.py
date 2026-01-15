N, M = map(int,input().split())
przystanki = []
ile_osob = 0
czy_przekroczyl = False
for i in range(N):
    przystanki.append(list(map(int,input().split())))
for przystanek in przystanki:
    ile_osob += przystanek[0]
    ile_osob -= przystanek[1]
    if ile_osob > M:
        czy_przekroczyl = True
        break
if czy_przekroczyl:
    print('NIE')
else:
    print('TAK')