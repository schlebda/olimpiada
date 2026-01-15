from array import array

wiersz = 'Bogdanowicz Stanislaw,pat.gawelczyk@gmail.com,ptr.bogdanowicz@gmail.com,538,100,75,12,0.94,17.28,4.84,13.96,27,14.36,9.32,19.08,45,134'.split(',')
print(wiersz)
arr = [1, 3, 4, 5]
suma = 0
for a in arr:
    suma += a
print(suma)

for w in wiersz:
    print(w)