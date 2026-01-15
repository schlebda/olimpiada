# # # # # # # def pokaz_informacje(nazwa, cena, czy_dostepny):
# # # # # # #     print(f"Produkt: {nazwa}")
# # # # # # #     print(f"Cena: {cena} zł")
# # # # # # #     if czy_dostepny:
# # # # # # #         print("Status: Dostępny ✓")
# # # # # # #     else:
# # # # # # #         print("Status: Niedostępny ✗")
# # # # # # #
# # # # # # # # Wywołania z różnymi typami danych
# # # # # # # pokaz_informacje("Gra komputerowa", 59.99, True)
# # # # # # # print()
# # # # # # # pokaz_informacje("Puzzle", 25.50, False)
# # # # # # # #
# # # # # # def podaj_ulubiona_liczbe():
# # # # # #     return 7
# # # # # #
# # # # # # # Wywołanie funkcji i zapisanie wyniku
# # # # # # moja_liczba = podaj_ulubiona_liczbe()
# # # # # # print(f"Moja ulubiona liczba to: {moja_liczba}")
# # # # # #
# # # # # # # Można też użyć wyniku bezpośrednio
# # # # # # print(f"Podwojona ulubiona liczba: {podaj_ulubiona_liczbe() * 2}")
# # # # #
# # # # # def stworz_powitanie(imie):
# # # # #     wiadomosc = f"Cześć {imie}! Miło Cię poznać!"
# # # # #     return wiadomosc
# # # # # # wiadomosc zwrucona
# # # # #
# # # # # # Używanie funkcji
# # # # # powitanie_dla_tomka = stworz_powitanie("Tomek")
# # # # # powitanie_dla_ani = stworz_powitanie("Ania")
# # # # #
# # # # # print(powitanie_dla_tomka)
# # # # # print(powitanie_dla_ani)
# # # # #
# # # # # # Można też użyć wyniku w dalszych operacjach
# # # # # dlugie_powitanie = stworz_powitanie("Kasia") + " Jak się masz?"
# # # # # print(dlugie_powitanie)
# # # #
# # # # def dodaj_z_print(a, b):
# # # #     wynik = a + b
# # # #     print(f"Wynik: {wynik}")
# # # #
# # # # # Wywołanie funkcji
# # # # dodaj_z_print(3, 5)  # Wyświetli: Wynik: 8
# # # #
# # # # # Ale nie możemy wykorzystać wyniku!
# # # # # suma = dodaj_z_print(3, 5)  # suma będzie None!
# # # def dodaj_z_return(a, b):
# # #     wynik = a + b
# # #     return wynik
# # #
# # # Wywołanie funkcji
# # suma = dodaj_z_return(3, 5)
# # print(f"Zapisany wynik: {suma}")
# #
# # # Możemy używać wyniku w dalszych obliczeniach
# # podwojona_suma = suma * 2
# # print(f"Podwojona suma: {podwojona_suma}")
#
# def dodaj_kompletnie(a, b):
#     wynik = a + b
#     print(f"Obliczam: {a} + {b}")  # Informacja dla użytkownika
#     return wynik                   # Zwracamy wynik do dalszego użycia
#
# # Wywołanie funkcji
# print("Zaczynam obliczenia...")
# suma = dodaj_kompletnie(7, 3)
# print(f"Otrzymany wynik: {suma}")
#
# def podziel_z_reszta(dzielna, dzielnik):
#     wynik = dzielna // dzielnik  # Dzielenie całkowitoliczbowe
#     reszta = dzielna % dzielnik  # Reszta z dzielenia
#     return wynik, reszta
#
# # # Odbieranie dwóch wartości
# # wynik, reszta = podziel_z_reszta(17, 5)
# # print(f"17 ÷ 5 = {wynik} reszty {reszta}")

def sprawdz_haslo(haslo):
    if len(haslo) < 6:
        return "Hasło za krótkie!"

    if haslo.isdigit():
        return "Hasło nie może składać się tylko z cyfr!"

    if haslo.islower():
        return "Hasło musi zawierać wielką literę!"

    return "Hasło jest poprawne!"


# Testowanie funkcji
print(sprawdz_haslo("abc"))  # Za krótkie
print(sprawdz_haslo("123456"))  # Same cyfry
print(sprawdz_haslo("haslotest"))  # Bez wielkiej litery
print(sprawdz_haslo("HasloTest"))  # Poprawne
# #
# # # Można też odebrać jako jedną tuplę
# # wszystko = podziel_z_reszta(23, 7)
# # # print(f"Wynik i reszta: {wszystko}")