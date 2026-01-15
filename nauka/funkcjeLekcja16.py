# Napisz funkcje, które zwracają wyniki operacji:
# poteguj(liczba, wykladnik) - zwraca liczbę podniesioną do potęgi
# pierwiastek_kwadratowy(liczba) - zwraca pierwiastek kwadratowy (użyj liczba ** 0.5)
# wartosc_bezwzgledna(liczba) - zwraca wartość bezwzględną liczby
from parzysteNieparzyste import nieparzyste



def poteguj(liczba, wykladnik):
    return liczba ** wykladnik

def pierwiastek_kwadratowy(liczba):
    return liczba ** 0.5

def wartosc_bezwzgledna(liczba):
    if liczba < 0:
        return liczba * -1
    else:
        return liczba

wynik = poteguj(2,3)
print(f'to jest wynik:{wynik}')
wynik = pierwiastek_kwadratowy(64)
print(f'to jest wynik:{wynik}')
print(wartosc_bezwzgledna(-3))

0.2

# Napisz funkcje do pracy z napisami:
#
# policz_litery(tekst) - zwraca liczbę liter w tekście
# odwroc_tekst(tekst) - zwraca tekst odwrócony
# pierwsza_i_ostatnia(tekst) - zwraca pierwszą i ostatnią literę jako tuple
#

def policz_litery(tekst):
    return  len(tekst)

print(policz_litery('kotek'))

def odwroc_tekst(tekst):
    return tekst[::-1]
print(odwroc_tekst('kotek'))

0.3

# Napisz funkcję czy_pelnoletni(wiek), która zwraca True jeśli osoba jest pełnoletnia (18+), a False w przeciwnym przypadku.
# Przetestuj funkcję dla różnych wieków.

def czy_pelnoletni(wiek):
    if wiek >= 18:
        print('jest pelnoletni')
        return True
    else:
        print('nie jest pelnoletni')
        return False
czy_pelnoletni(12)
czy_pelnoletni(20)

0.4

# Napisz funkcje do analizy ocen:
#
# oblicz_srednia(lista_ocen) - zwraca średnią ocen
# najwyzsza_ocena(lista_ocen) - zwraca najwyższą ocenę
# ile_piatek(lista_ocen) - zwraca liczbę piątek na liście
# czy_ma_szanse_na_czerwony_pasek(lista_ocen) - zwraca True jeśli średnia >= 4.75

def oblicz_srednia(lista_ocen):
    srednia = sum(lista_ocen)/len(lista_ocen)
    return srednia
print(f'srednia ocen: {oblicz_srednia([5,5,5,5,5,6]):.2f}')

def najwyzsza_ocena(lista_ocen):
    maxOcena = max(lista_ocen)
    return maxOcena
print(f'najwyzsza ocena to:{najwyzsza_ocena([5,5,5,5,5,6])}')

def ile_piatek(lista_ocen):
    counter = 0
    for ocena in lista_ocen:
        if ocena == 5:
            counter += 1
    print(counter)
    return counter
print(f'liczba piątek to: {najwyzsza_ocena([5,5,5,5,5,6])}')

def czy_ma_szanse_na_czerwony_pasek(lista_ocen):
    if oblicz_srednia(lista_ocen) >= 4.75:
        return True
    else:
        return False
print(czy_ma_szanse_na_czerwony_pasek([5,5,5,5,5,6]))


# Napisz funkcję analizuj_liste(lista_liczb), która zwraca tuple zawierającą:
#
# sumę wszystkich elementów
# liczbę elementów parzystych
# liczbę elementów nieparzystych

def analizuj_liste(lista_liczb):
    counterParzyste = 0
    counterNieParzyste = 0
    suma = sum(lista_liczb)
    for liczba in lista_liczb:
        if liczba % 2 == 0:
            counterParzyste += 1
        else:
            counterNieParzyste += 1
    print(f'wszystkie parzyste liczby: {counterParzyste} wszystkie parzyste liczby: {counterNieParzyste} suma liczb: {suma}')
    return counterParzyste, counterNieParzyste, suma
print(f'oto lista liczb: {analizuj_liste([1,6,9,0,3,4,5,6])}')







