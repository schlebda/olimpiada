H, M, S = map(int,input().split())
if S < 59:
    S += 1
else:
    S = 0
    if M < 59:
        M += 1
    else:
        M = 0
        if H < 23:
            H += 1
        else:
            H = 0
if H < 10:
    H = '0' + str(H)
if M < 10:
    M = '0' + str(M)
if S < 10:
    S = '0' + str(S)
print(H, M, S,sep=':')
