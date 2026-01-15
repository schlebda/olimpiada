liczba = int(input())
czy_rosnace = True
cyfry = list(map(int,str(liczba)))
for i in range(len(cyfry)-1):
    if cyfry[i]>cyfry[i+1]:
        czy_rosnace = False
        break
if czy_rosnace:
    print('TAK')
else:
    print('NIE')