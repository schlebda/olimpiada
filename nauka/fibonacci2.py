min = int(input())
max = int(input())
F = (max+1) * [0]
F[0] = 0
F[1] = 1
for n in range(2, max+1):
    F[n] = F[n-1] + F[n-2]
for n in range(min, max):
    print(n, F[n])
