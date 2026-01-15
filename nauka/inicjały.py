# Zadanie 1.1: Twoje inicjały
# Napisz program, który poprosi o twoje imię i nazwisko, a następnie wyświetli twoje inicjały wielkimi literami.
from curses.ascii import isupper

print('PODAJ SWOJE IMIE I NAZWISKO:')
imie = input()
nazwisko = input()

print(imie[0].upper() + nazwisko[0].upper())




