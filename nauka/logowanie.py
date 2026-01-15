# sprawdz_login(login) - zwraca True jeśli login ma 3-15 znaków i zawiera tylko litery i cyfry
# sprawdz_haslo(haslo) - zwraca True jeśli hasło ma minimum 6 znaków, zawiera małą i wielką literę oraz cyfrę
# zaloguj_uzytkownika(login, haslo, poprawny_login, poprawne_haslo) - zwraca tuple (czy_zalogowano, komunikat)

def sprawdz_login(login):
    if len(login) >= 3 and len(login) <= 15 and login.isalnum():
        return True
    return False

def sprawdz_haslo(haslo):
    malaLitera = False
    duzaLitera = False
    cyfra = False
    if len(haslo) < 6:
        return False
    for znak in haslo:
        if znak.islower():
            malaLitera = True
        elif znak.isupper():
            duzaLitera = True
        elif znak.isdigit:
            cyfra = True
    if malaLitera and duzaLitera and cyfra:
        return True
    else:
        return False

if sprawdz_login('3233232233232322323243'):
    print('Brawo Jasiu, dobry login!')
else:
    print('Oj Jasiu, wymyśl lepszy login, bo ten jest słabiutki :( :( :(')

if sprawdz_haslo('ui4Dssjj'):
    print('tak Jasiu, wpadłeś na genialne haaslo!!! :) :) :)')
else:
    print('Jasiu! Twoje hasło wykracza poza inteligęcje muchy... :( :( :(')