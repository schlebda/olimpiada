# Napisz program, który pozwala użytkownikowi zagrać w grę "Kamień, papier, nożyce" przeciwko komputerowi. Program powinien:
#
# Poprosić użytkownika o wybór (kamień, papier lub nożyce)
# Wylosować wybór komputera
# Określić zwycięzcę według zasad gry
# Wyświetlić wybór komputera i wynik gry
#
# Podpowiedź: Do losowania wyboru komputera możesz użyć:

import random

computerChoice = random.choice(["kamień", "papier", "nożyce"])
pleyer = int(input('wybierz gracza od 1 do 2\n'))
print('witaj pieyerze',pleyer)
choice = input('wpisz "papier" "kamień" lub "nożyce"\n')
print("Mój przyjaciel komputer wylosował: ", computerChoice)
if computerChoice == "papier" and choice == "nożyce":
    print('wygrałeś')
elif computerChoice == "nożyce" and choice == "papier":
    print('przegrałeś')
elif computerChoice == 'kamień' and choice == 'papier':
    print('wygrałeś')
elif computerChoice == 'papier' and choice == 'kamień':
    print('przegrałeś')
elif computerChoice == 'kamień' and choice == 'nożyce':
    print('przegrałeś')
elif computerChoice == 'nożyce' and choice == 'kamień':
    print('wygrałeś')
elif computerChoice == choice:
    print('remis')


