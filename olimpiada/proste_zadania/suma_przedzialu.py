A, B, C  = map(int,input().split())
suma_podzielnych = 0
for n in range(A,B+1):
    if n % C == 0:
        suma_podzielnych += n
print(suma_podzielnych)