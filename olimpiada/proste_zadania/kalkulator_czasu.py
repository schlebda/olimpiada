H, M, S = map(int, input().split(':'))
s = int(input())
godzina_w_sekundach = H * 60**2 + M * 60 + S
godzina_w_sekundach += s
wynik_H = godzina_w_sekundach//60**2
wynik_M = (godzina_w_sekundach - wynik_H * 60**2)//60
wynik_S = godzina_w_sekundach -wynik_H * 60**2 - wynik_M * 60
if wynik_H > 23:
    wynik_H -= 24
if wynik_H < 10:
    wynik_H = '0' + str(wynik_H)
if wynik_M < 10:
    wynik_M = '0'+str(wynik_M)
if wynik_S < 10:
    wynik_S = '0' + str(wynik_S)
print(wynik_H, wynik_M, wynik_S, sep=':')
