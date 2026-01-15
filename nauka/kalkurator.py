# Napisz program kalkulatora z menu.
# Program powinien wyświetlać menu z opcjami (dodawanie, odejmowanie, mnożenie, dzielenie, wyjście)
# i wykonywać odpowiednie operacje na dwóch liczbach podanych przez użytkownika.
# Program powinien działać w pętli tak długo, aż użytkownik wybierze opcję wyjścia.
def menu():
    print('---MENU---')
    print('1. dodawanie')
    print('2. odejmowanie')
    print('3. mnożenie')
    print('4. dzielenie')
    print('5. wyjscie')
while True:
    menu()
    wybór = int(input('wybierz opcję od 1 do 5: '))
    if wybór == 5:
        print()
        break
    liczba1 = int(input('podaj pierwszą liczbę: '))
    liczba2 = int(input('podaj drugą liczbę: '))

    if wybór == 1:
        print('wynik =', liczba1 + liczba2)
    elif wybór == 2:
        print('wynik =', liczba1 - liczba2)
    elif wybór == 3:
        print('wynik =', liczba1 * liczba2)
    elif wybór == 4:
        print('wynik =', liczba1 / liczba2)

