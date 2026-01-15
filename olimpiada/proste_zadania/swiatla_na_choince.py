swiatelka = input()
ladna = True
for s in range(len(swiatelka)-1):
    if swiatelka[s] == swiatelka[s+1]:
        ladna = False
        break
if not ladna:
    ladna = True
    for s in range(len(swiatelka)-1):
        if swiatelka[s] != swiatelka[s+1]:
            ladna = False
            break
if ladna:
    print('LADNA')
else:
    print('NIELADNA')
