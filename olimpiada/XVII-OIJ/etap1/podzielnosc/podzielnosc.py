N = int(input())
resta  = N % 9
if resta == 0:
    print(N)
else:
    ostatnia_cyfra = N % 10
    if N < 10:
        print(9)
    elif ostatnia_cyfra - resta >= 0:
        print(N - resta)
    else:
        print(N + 9 - resta)