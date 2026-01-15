N, M = map(int, input().split())
obrazek = []
for i in range(N):
    obrazek.append(list(input()))
for m in range(M):
    ile_gwiazdek = 0
    for n in range(N):
        if obrazek[n][m] == '*':
            ile_gwiazdek += 1
            obrazek[n][m] = '.'
        elif obrazek[n][m] == '#':
            for i in range(ile_gwiazdek):
                obrazek[n - i - 1][m] = '*'
            ile_gwiazdek = 0
for w in obrazek:
    print(''.join(w))