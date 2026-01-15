napis = input()
OIJ = ['o', 'i', 'j']
counter = 0
for litera in napis:
    if litera == 'o' and len(OIJ) == 3:
        OIJ.remove('o')
    if litera == 'i' and len(OIJ) == 2:
        OIJ.remove('i')
    if litera == 'j' and len(OIJ) == 1:
        counter += 1
        OIJ = ['o', 'i', 'j']
if counter == 0:
    print('NIE')
else:
    print(counter)



