# Napisz program symulujący system rezerwacji biletów kinowych. Program powinien:
#
# Zapytać o wiek osoby kupującej bilet
# Zapytać, czy osoba posiada kartę zniżkową (tak/nie)
# Zapytać, czy bilet jest na seans 3D (tak/nie)
#
# Następnie program powinien obliczyć cenę biletu według zasad:
#
# Podstawowa cena biletu: 20 zł
# Dzieci poniżej 10 lat: 50% zniżki
# Seniorzy powyżej 65 lat: 30% zniżki
# Posiadacze karty zniżkowej: dodatkowe 10% zniżki (naliczane po innych zniżkach)
# Bilet na seans 3D: dopłata 5 zł
#
# Program powinien wyświetlić obliczoną cenę biletu oraz informacje o naliczonych zniżkach.

wiek = int(input('podaj swój wiek\n'))
karta = input('czy posiadasz karte zniżkową? (true, false)\n')
seans3d = input('czy idziesz na seans filmowy 3D? (true, false)\n')
cena = 20

if wiek < 10:
    cena =  cena * 0.5
    print('Masz 50% zniżki')
elif wiek > 65:
    cena = cena * 20 * 0.7
    print('Masz 30% zniżki')
if karta == 'true':
    cena = cena * 0.9
    print('Masz 10% zniżki za kartę')
if seans3d == 'true':
    cena = cena + 5
print('cena = ', cena)
