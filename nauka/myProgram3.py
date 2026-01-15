x = int(input())
F = [0, 1]
maxF = 1
while maxF<x:
    maxF = F[-1] + F[-2]
    F.append(maxF)

while

