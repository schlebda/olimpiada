S = list(input())
nowe_S = []
for i in range(len(S)):
    if S[i] == 'a':

        nowe_S.append('a')
    elif S[i] == 'd':
        if 'a' in nowe_S:
            nowe_S.remove('a')
print(''.join(nowe_S))