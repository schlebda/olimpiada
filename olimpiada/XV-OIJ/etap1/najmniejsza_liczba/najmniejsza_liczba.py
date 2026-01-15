liczba = input().split()
liczba.sort()

if liczba[0] == '0':
    if liczba[1] == '0':
        print(liczba[2], '00',sep='')
    else:
        print(liczba[1],'0', liczba[2],sep='')
else:
    print(''.join(liczba))