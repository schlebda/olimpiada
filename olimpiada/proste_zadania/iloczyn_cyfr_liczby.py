liczba = int(input())
cyfry = list(map(int,str(liczba)))
ilocczyn = 1
for c in cyfry:
    ilocczyn *= c
print(ilocczyn)

