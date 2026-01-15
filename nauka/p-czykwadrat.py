def isSquare(m):
    i = 1
    while i**2 <= m:
        if i**2 == m:
            return True, i
        i += 1
    return False, -1

n = int(input())
isSquare, p = isSquare(n)
if isSquare:
    print('TAK', p)
else:
    print('NIE')