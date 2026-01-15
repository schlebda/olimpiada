#Napisz program, który sprawdza, czy osoba może przystąpić do egzaminu na prawo jazdy kategorii B. W Polsce osoba musi mieć co najmniej 18 lat. Program powinien pobierać wiek od użytkownika i wyświetlać odpowiedni komunikat.
wiek = int(input())
if wiek >= 18:
    print('Możesz zdać prawojazdy :)')
else:
    print('Nie możesz zdawać prawojazdów')