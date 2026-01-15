#Napisz program, który pobiera ocenę w postaci liczby (1, 2, 3, 4, 5, 6) i wyświetla jej słowny odpowiednik (niedostateczny, dopuszczający, dostateczny, dobry, bardzo dobry, celujący). Jeśli użytkownik poda liczbę spoza zakresu 1-6, program powinien wyświetlić komunikat o błędzie.

ocena = int(input('podaj liczbę od 1 do 6\n'))
if ocena == 1 and ocena < 2:
    print('niedostateczny')
elif ocena >= 2 and ocena < 3:
    print('dopuszczający')
elif ocena >= 3 and ocena < 4:
    print('dostateczny')
elif ocena >= 4 and ocena < 5:
    print('dobry')
elif ocena >= 5 and ocena < 6:
    print('bardzo dobry')
elif ocena >= 6 and ocena < 7:
    print('celujący')
else:
    print('ERROR')
