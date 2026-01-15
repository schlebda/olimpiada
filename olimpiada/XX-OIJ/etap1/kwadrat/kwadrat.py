kwadrat = []
czy_zle = False
for i in range(5):
    kwadrat.append(list(input()))
for i in range(len(kwadrat)):
    for j in range(len(kwadrat)):
        if kwadrat[j][i] == '?'and kwadrat[i][j] == '?':
            kwadrat[j][i] = kwadrat[i][j] = 'A'
        if i == j and kwadrat[i][j] == '?':
            kwadrat[i][j] = 'A'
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
if czy_zle == False:
    for w in kwadrat:
        print(''.join(w))
