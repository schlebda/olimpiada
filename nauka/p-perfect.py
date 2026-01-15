n = int(input())
p = 1
sumDiv = 0
while p<n:
    if n % p == 0:
        sumDiv += p
    p += 1
if sumDiv == n:
    print('TAK')
else:
    print('NIE')