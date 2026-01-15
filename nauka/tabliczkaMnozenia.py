# Napisz program, który wyświetli tabliczkę mnożenia dla liczby podanej przez użytkownika.
# Program powinien wyświetlić mnożenie tej liczby przez liczby od 1 do 10.

liczba = int(input('podaj liczbe: \n'))
for i in list(range(1,11)):
    print(liczba * i)