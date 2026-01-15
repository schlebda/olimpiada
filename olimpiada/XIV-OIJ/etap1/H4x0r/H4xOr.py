# Litera Cyfra
# a 4
# e 3
# i 1
# o 0
# s 5
napis = list(input())
for z in range(len(napis)):
    if napis[z] == 'a':
        napis[z] = '4'
    elif napis[z] == 'e':
        napis[z] = '3'
    elif napis[z] == 'i':
        napis[z] = '1'
    elif napis[z] == 'o':
        napis[z] = '0'
    elif napis[z] == 's':
        napis[z] = '5'
zdanie = ''.join(napis)
print(zdanie)

