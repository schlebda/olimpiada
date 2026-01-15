# Napisz program, który symuluje grę w kości. Program powinien:
#
# Rzucać dwiema kośćmi (losować dwie liczby od 1 do 6)
# Wyświetlać wynik rzutu
# Pytać użytkownika, czy chce rzucić ponownie
# Śledzić sumę wszystkich rzutów
# Kończyć się, gdy użytkownik nie chce już rzucać lub suma przekroczy 100

import random

kontynuuuj = True
suma = 0
while kontynuuuj and suma <= 100:
    liczba1 = random.randint(1, 6)
    liczba2 = random.randint(1, 6)
    print(liczba1)
    print(liczba2)
    sumaRzutu = liczba1 + liczba2
    print('oto suma',sumaRzutu)
    odpowiedz = input('czy chcesz rzucać jeszcze raz? (TAK/NIE)\n')
    suma += sumaRzutu
    if odpowiedz == 'nie':
        kontynuuuj = False
        print('Dziękuję za grę!')
        print('suma:',suma)

