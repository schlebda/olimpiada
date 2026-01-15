# Napisz program, który pobiera wiek użytkownika i sprawdza, czy jest on nastolatkiem (wiek od 13 do 19 lat). Program powinien wyświetlić odpowiedni komunikat.

wiek = int(input('podaj wiek:\n'))
if wiek >= 10 and wiek <= 19:
    print('JESTEŚ NASTOLATKIEM !')
else:
    print('NIE JESTEŚ NASTOLATKIEM 😪')