# Napisz program, który losuje liczbę od 1 do 100, a następnie pozwala użytkownikowi zgadywać tę liczbę.
# Program powinien informować użytkownika, czy jego strzał jest za wysoki, za niski, czy poprawny.
# Gra kończy się, gdy użytkownik odgadnie liczbę lub zrezygnuje (wprowadzając 0).

import random

liczba = random.randint(1, 100)
zgadnietaLiczba = -1
while zgadnietaLiczba != liczba and zgadnietaLiczba != 0:
    zgadnietaLiczba = int(input('podaj liczbę\n'))
    if zgadnietaLiczba < liczba:
        print('twoja liczba jest mniejsza niż liczba wylosowana :(')
    elif zgadnietaLiczba > liczba:
        print('wybrałeś za dużą liczbę :(')
if zgadnietaLiczba != 0:
    print('BRAWO!!! Zgadłeś :)')

