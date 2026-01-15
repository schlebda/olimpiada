S = list(input())
wyjscie = []
for i in range(len(S)):
    if S[i] == 'd':
        if len(wyjscie) > 0:
            maxZnak = max(wyjscie)
            wyjscie.remove(maxZnak)
    else:
        wyjscie.append(S[i])
print(''.join(wyjscie))