przyciski = ['','','ABC','DEF','GHI','JKL','MNO','PQRS','TUV','WXYZ']
numer = input().strip()
K = int(input())
wynik = []
K -= 1
for i in range(len(numer)-1, -1, -1):
    cyfra = int(numer[i])
    przycisk = przyciski[cyfra]
    indeks = K % len(przycisk)
    wynik.append(przycisk[indeks])
    K //= len(przycisk)
wynik.reverse()
print(''.join(wynik))