# Napisz program symulujący prosty bankomat. Program powinien:
#
# Zaczynać z kontem o saldzie 1000 zł
# Wyświetlać menu z opcjami (sprawdź saldo, wpłać pieniądze, wypłać pieniądze, wyjdź)
# Wykonywać odpowiednie operacje na saldzie
# Nie pozwalać na wypłacenie więcej niż jest na koncie
# Wyświetlać komunikaty o powodzeniu lub niepowodzeniu operacji
# Działać w pętli, aż użytkownik wybierze opcję wyjścia

# Konto standardowe (bez opłat, limit wypłaty 500 zł)

# Konto premium (bez opłat, limit wypłaty 1000 zł, bonus 10% od wpłat)

# Konto studenckie (opłata 1 zł za wypłatę, limit 300 zł)

import random


print('\n---WYBIERZ KONTO---')
def kontoStandardowe():
    print('1. konto standardowe (limit wypłaty 500 zł)')
def kontoPremium():
    print('2. konto premium (limit 1000 zł, bonus 10% od wypłat')
def kontoStudenckie():
    print('3. konto studenckie (limit 300 zł)')
def menu():
    print('\n---MENU BANKU---')
    print('1. sprawdż saldo')
    print('2. wpłać pieniądze ')
    print('3. wypłać pieniądze')
    print('4. sprawdź całą historię')
    print('5. sprawdź pięć ostatnich operacji')
    print('6. zaagraj w kości')
    print('7. wyjście')

suma = 0
kontynuuuj = True
saldo = 1000
dobryPin = '2006'
historia = []
pin = ''
walidacja = False
while True:
    if counter == 3:
        print('BUUUU!!! konto zostało zablokowane ☠☠☠☠☠☠☠☠☠☠️')
        break
    pin = input('podaj 4-cyfrowy pin\n')
    if pin != dobryPin:
        counter += 1
        print('Pin nieprawidłowy! Spróbuj ponownie')
    else:
        walidacja = True
        print('Witaj w banku internetowym ING 🦁!')
        break


while walidacja:
    menu()
    wyborKonta = int(input('wybierz konta (od 1 do 3'))
    wybor = int(input('wybierz operację od 1 do 7: '))

    if wybor == 1 :
        print('twoje saldo to:',saldo)

    elif wybor == 2:
        wplata = int(input('podaj kwotę wpłaty: '))
        historia.append(f'wpłata: {wplata}')
        saldo += wplata
        print('teraz twoje saldo wynosi:',saldo)

    elif wybor == 3 and wyborKonta == 1:
        wyplata = int(input('podaj kwotę wyplaty: '))
        if wyplata > 500:
            print('niestety operacja nie powiodła się')
            print(f'{kontoStandardowe()}')
        else:
            wyplata = int(input('podaj kwotę wyplaty: '))
            saldo -= wyplata
            print('twoje saldo to: ',saldo)
            historia.append(f'wypłata: {wyplata}')
        if wyplata > 500:
            saldo += wyplata
            print('niestety operacja nie powiodła się')
            print(f'{kontoStandardowe()}')

    elif wybor == 3 and wyborKonta == 2:
        wyplata = int(input('podaj kwotę wyplaty: '))
        historia.append(f'wypłata: {wyplata}')
        saldoWczesne = saldo
        saldoWczesne - wyplata
        print(saldoWczesne)
        saldo += 0.10 / 100 * wyplata
        saldoWczesne - saldo
        saldoWczesne + saldo
        print('dostajesz bonus',saldo)
        if wyplata > 1000:
            print('niestety operacja nie powiodła się')
            print(f'{kontoPremium()}')
    elif wybor == 4:
        print('historia operacji:')
        for operacja in historia:
            print(operacja)
    elif wybor == 5:
        print('historia ostatnich pięciu operacji')
        for i in historia[-5:]:
            print(i)
    elif wybor == 6:
        if stawka > saldo-100 or stawka/2 > saldo-100:
            stawka = int(input('podaj stawkę'))
            while kontynuuuj:
                liczba1 = random.randint(1, 6)
                liczba2 = random.randint(1, 6)
                print(liczba1)
                print(liczba2)
                sumaRzutu = liczba1 + liczba2
                if sumaRzutu == 7 or sumaRzutu == 11:
                 print(f'wygrałeś/łaś podwujną stawkę:{stawka * 2}')
            if sumaRzutu == 2 or sumaRzutu == 3 or sumaRzutu == 12:
                print(f'przegrałeś/łaś całą stawkę:{stawka - stawka}')
            if sumaRzutu != 7 or sumaRzutu != 11 or sumaRzutu != 2 or sumaRzutu != 3 or sumaRzutu != 12:
                print(f'wygrałeś/łaś połowę stawki:{stawka/2}')
            print('oto suma', sumaRzutu)
            odpowiedz = input('czy chcesz rzucać jeszcze raz? (TAK/NIE)\n')
            suma += sumaRzutu
            if odpowiedz == 'nie':
                kontynuuuj = False
                print('Dziękuję za grę!')

    elif wybor == 7:
        break

print('Dziękuje za skorzystanie z Banku internetowego ING ®!')

# sprawdż z tatą lub bez o co chodzi z tym podwujnym wyświetlaniem tekstu 'podaj kwotę wpłaty' w 3 operacji konta pierwszego.
# popraw też to z tymi procentami w 3 operacji konta drugiego oraz te rzeczy typu saldoWczesne - saldo
# tak poza tym wrzystko mi działa.:)
# dorub resztę kąt w trzeciej operacji.
# popraw  bonus