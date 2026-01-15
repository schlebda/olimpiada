# Napisz funkcję pokaz_oceny(imie_ucznia, lista_ocen), która wyświetla imię ucznia,
# wszystkie jego oceny oraz średnią. Przetestuj funkcję z różnymi listami ocen.

def pokazOceny(imieUcznia, listaOcen):
    print(f'cześć {imieUcznia}! Oto twoje oceny:{listaOcen}')
pokazOceny('żuk', [4, 6, 5, 4, 3, 3, 1])