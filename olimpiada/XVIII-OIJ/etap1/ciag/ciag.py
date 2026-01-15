N = int(input())
ciag = list(map(int, input().split()))
wynik = 0
TAB = [0] * (1000000 + 1)
for liczba in ciag:
    TAB[liczba] += 1
for i in range(len(TAB)-1,0,-1):
    if TAB[i] > 1:
        wynik += TAB[i] - 1
        TAB[i-1] += TAB[i] - 1
print(wynik)