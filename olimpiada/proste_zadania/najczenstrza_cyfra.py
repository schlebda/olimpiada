N = int(input())
licznik_cyfr = [0] * 10
while N != 0:
    ostatnia_cyfra = N % 10
    licznik_cyfr[ostatnia_cyfra] += 1
    N = N//10
maks = maks_index = 0
for i in range(10):
    if licznik_cyfr[i] > maks:
        maks_index = i
        maks = licznik_cyfr[i]
print(maks_index)