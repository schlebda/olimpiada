A, B = map(int,input().split())
if A + B == 7 or (A + B > 8 and (A + B) % 2 == 0):
    print('SZCZESLIWA')
else:
    print('NIESZCZESLIWA')