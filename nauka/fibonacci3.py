MAX  = int(input())
F = (MAX+1) * [0]
F[0] = 0
F[1] = 1
for n in range(2, MAX+1):
    F[n] = F[n-1] + F[n-2]
print(F[MAX],'XD','LOL','WOW')
