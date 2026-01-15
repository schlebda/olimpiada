kwadrat = []
for i in range(5):
    kwadrat.append(list(input()))
czy_zle = False
for i in range(len(kwadrat)):
    for j in range(len(kwadrat)):
        if (i == j and kwadrat[i][j] == '?') or (kwadrat[i][j] == '?' and kwadrat[j][i] == '?'):
            kwadrat[i][j] = kwadrat[j][i] = 'A'
        if kwadrat[i][j] == '?':
            kwadrat[i][j] = kwadrat[j][i]
        if kwadrat[j][i] == '?':
            kwadrat[j][i] = kwadrat[i][j]
        if kwadrat[i][j] != kwadrat[j][i]:
            print('NIE')
            czy_zle = True
            break
    if czy_zle:
        break
if not czy_zle:
    for w in kwadrat:
        print(''.join(w))
