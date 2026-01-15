import math

N = int(input())
odpowiedz=''
wysokosc = math.floor(math.sqrt(N))
szerokosc = N//wysokosc

ile_zostalo = N-wysokosc * szerokosc
if ile_zostalo > 0:
    odpowiedz += 'G'* (wysokosc + 1)
    odpowiedz += 'P' * ile_zostalo
    odpowiedz += 'D'
    odpowiedz += 'P'*(szerokosc-ile_zostalo)
    odpowiedz += 'D'*wysokosc
    odpowiedz += 'L'*szerokosc
else:
    odpowiedz = 'G'* wysokosc + 'P'* szerokosc + 'D'* wysokosc + 'L' * szerokosc
print(odpowiedz)