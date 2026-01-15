import math
poprawny_kod = input()
zly_kod = input()
czy_blisko = False
for c in range(3):
    if zly_kod[c] == zly_kod[c]:
        print('BLISKO')
        czy_blisko = True
        exit()
dobra_suma = int(poprawny_kod[0])+int(poprawny_kod[1])+int(poprawny_kod[2])
zla_suma = int(zly_kod[0])+int(zly_kod[1])+int(zly_kod[2])
if abs(zla_suma - dobra_suma) <= 2:
    print('BLISKO')
else:
    print('DALEKO')