N = int(input())
liczba = []
while N != 0:
    liczba.append(N % 5)
    N //= 5
liczba.reverse()
for cyfra in liczba:
    print(cyfra * 2,end='')
