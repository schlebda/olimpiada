x = int(input())
F = [0, 1]
maxF = 1
while maxF<x:
    maxF = F[-1] + F[-2]
    F.append(maxF)

n = len(F)-2
while x > 0:
    if F[n] <= x:
        print(F[n])
        x -=F[n]
    n -= 1