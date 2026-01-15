# Tworzy listę co najmniej 8 imion
# Pyta użytkownika o literę
# Tworzy nową listę zawierającą tylko te imiona, które zaczynają się na podaną literę
# Wyświetla obie listy (oryginalną i przefiltrowaną)
# Informuje, ile imion spełniło kryterium

imiona = ['Ala', 'Maciek', 'Jola', 'Benio', 'Szymek', 'Irena', 'Natalia', 'Łukasz']
litera = input()
filtracja = []
for imie in imiona:
    if imie.startswith(litera):
        filtracja.append(imie)
print(filtracja)
print(len(filtracja))   