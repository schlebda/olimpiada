n = int(input())
m = int(input())
k = int(input())
if k >= m * n:
    print('NIEMOŻLIWE')
elif k % n == 0 or k % m == 0:
    print('TAK')
else:
    print('NIE')
