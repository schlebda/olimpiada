#Napisz program, który oblicza cenę z rabatem. Program powinien zapytać o cenę produktu oraz ilość sztuk. Następnie, w zależności od ilości, powinien zastosować odpowiedni rabati rabat:

#1-4 sztuki: brak rabatu
#5-9 sztuk: 10% rabatu
#10-19 sztuk: 20% rabatu
#20 lub więcej sztuk: 30% rabatu

ilosc = int(input('podaj ilość produktów\n'))
cena = int(input('podaj cenę produktu\n'))
cenaWszystkiego = cena * ilosc
if ilosc >= 1 and ilosc <= 4:
    print('brak rabatu')
elif ilosc >= 5 and ilosc <= 9:
    print('oto cena: ', cenaWszystkiego - (cenaWszystkiego * 0.1))
elif ilosc >= 10 and ilosc <= 19:
    print('oto cena: ', cenaWszystkiego - (cenaWszystkiego * 0.2))
else:
    print('oto cena:',cenaWszystkiego - (cenaWszystkiego * 0.3) )



