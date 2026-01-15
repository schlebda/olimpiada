# Napisz program, który pyta użytkownika o hasło tak długo, aż wprowadzi poprawne hasło "Python123".
# Po podaniu poprawnego hasła program powinien wyświetlić komunikat powitalny.


dobreHaslo = 'Python123'
haslo = ''
while True:
    haslo = input('Podaj 10 znakowe haslo\n')
    if haslo != dobreHaslo:
        print('To nie haslo! Spróbuj ponownie')
    else:
        print('Witaj w programie żuka!🤣')
        break