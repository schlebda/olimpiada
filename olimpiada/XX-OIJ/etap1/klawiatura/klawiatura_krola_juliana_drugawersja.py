S = list(input())
wyjscie = []
maxZnak = 'a'
maxIndex = 0
stos = []
usuniete = set()
for i in range(len(S)):
    if S[i] == 'd':
        if len(wyjscie) > 0:
            usuniete.add(maxIndex)
    else:
        wyjscie.append(S[i])
        if S[i] > maxZnak:
            maxZnak = S[i]
            maxIndex = len(wyjscie)-1
print(''.join(wyjscie[i] for i in range(len(wyjscie)) if i not in usuniete))