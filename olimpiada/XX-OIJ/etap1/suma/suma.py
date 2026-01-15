A,B,C = map(int,input().split())
if (A + B) % 2 == 0:
    print('TAK')
    print(A, B)
elif (B + C) % 2 == 0:
    print('TAK')
    print(B, C)
elif (A + C) % 2 == 0:
    print('TAK')
    print(A, C)
else:
    print('NIE')