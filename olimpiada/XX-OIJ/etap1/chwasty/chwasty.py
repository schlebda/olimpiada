N, M = map(int,input().split())
pole = []
pole_wyjscie = [['']*M for _ in range(N)]
for i in range(N):
    pole.append(list(input()))
for i in range(N):
    for j in range(M):
        counter_gwiazdka = conter_hasz = 0
        if i-1 >= 0 and j-1 >= 0:
            if pole[i-1][j-1] == '#':
                conter_hasz += 1
            elif pole[i-1][j-1] == '*':
                counter_gwiazdka += 1
        if i-1 >= 0:
            if pole[i-1][j] == '#':
                conter_hasz += 1
            elif pole[i-1][j] == '*':
                counter_gwiazdka += 1

        if i-1 >= 0 and j+1 < M:
            if pole[i-1][j+1] == '#':
                conter_hasz += 1
            elif pole[i-1][j+1] == '*':
                counter_gwiazdka += 1

        if j-1 >= 0:
            if pole[i][j-1] == '#':
                conter_hasz += 1
            elif pole[i][j-1] == '*':
                counter_gwiazdka += 1

        if pole[i][j] == '#':
            conter_hasz += 1
        elif pole[i][j] == '*':
            counter_gwiazdka += 1

        if j+1 < M:
            if pole[i][j+1] == '#':
                conter_hasz += 1
            elif pole[i][j+1] == '*':
                counter_gwiazdka += 1

        if i+1 < N and j-1 >= 0:
            if pole[i+1][j-1] == '#':
                conter_hasz += 1
            elif pole[i+1][j-1] == '*':
                counter_gwiazdka += 1

        if i+1 < N:
            if pole[i+1][j] == '#':
                conter_hasz += 1
            elif pole[i+1][j] == '*':
                counter_gwiazdka += 1

        if i+1 < N and j+1 < M:
            if pole[i+1][j+1] == '#':
                conter_hasz += 1
            elif pole[i+1][j+1] == '*':
                counter_gwiazdka += 1

        if conter_hasz > counter_gwiazdka:
            pole_wyjscie[i][j] = '#'
        elif conter_hasz < counter_gwiazdka:
            pole_wyjscie[i][j] = '*'
        else:
            pole_wyjscie[i][j] = '.'

for wiersz in pole_wyjscie:
    print(''.join(wiersz))