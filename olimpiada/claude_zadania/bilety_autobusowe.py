A = input()
suma_pierwrzych = 0
suma_ostatnich = 0
for i in range(3):
    suma_pierwrzych += int(A[i])
for j in range(5,2,-1):
    suma_ostatnich += int(A[j])
if suma_pierwrzych != suma_ostatnich:
    print('ZWYKLY')
else:
    print('SZCZESLIWY')