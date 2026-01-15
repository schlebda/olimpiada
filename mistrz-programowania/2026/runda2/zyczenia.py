n = list(map(int, input()))
suma = sum(n)
while suma > 9:
    suma = sum(n)
    n = list(map(int,str(suma)))
if suma == 1:
    print('Szczesliwego Nowego Roku')
else:
    print(suma)