# Napisz program, który pobiera od użytkownika 5 imion i zapisuje je w liście. Następnie wyświetla te imiona w odwrotnej kolejności.

imiona = input().split(' ')
imiona.reverse()
for imie in imiona:
    print(imie)
