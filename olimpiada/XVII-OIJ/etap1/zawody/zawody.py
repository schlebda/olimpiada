LITERY = list(input())
mozliwosci = ['OIJ','EOIJ','IOI']

for konkurs in mozliwosci:
    czy_dobrze = True
    for litera in konkurs:
        if litera not in LITERY:
            print('N',end='')
            czy_dobrze = False
            break
    if czy_dobrze and konkurs == 'IOI':
        if LITERY.count('I') >= 2:
            print('T',end='')
        else:
            print('N',end='')
    if czy_dobrze and konkurs != 'IOI':
        print('T', end='')
