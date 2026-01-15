# Napisz program, który sumuje liczby wprowadzane przez użytkownika tak długo, aż wprowadzi 0.
# Na koniec program powinien wyświetlić sumę wszystkich wprowadzonych liczb (bez ostatniego 0).
suma = 0
while True:
    liczba = int(input())
    if liczba != 0:
        suma += liczba
    else:
        break
print(f"oto suma:{suma}")
