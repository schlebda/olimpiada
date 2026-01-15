liczba = int(input())
cyfry = list(map(int,str(liczba)))
if len(cyfry)%2 != 0:
    print(cyfry[len(cyfry)//2])
else:
    print(f'{cyfry[len(cyfry)//2-1]}{cyfry[len(cyfry)//2]}')
