#
# Stwórz listę co najmniej 6 kolorów. Następnie:
#
# Wyświetl pierwszy i ostatni kolor
# Dodaj dwa nowe kolory na koniec listy
# Usuń trzeci kolor z listy
# Wyświetl całą aktualną listę

kolory = ['brązowy', 'niebieski', 'zółty', 'fioletowy', 'czarny', 'granatowy']
print('to jest lista',kolory)
print ("Pierwszy kolor:",kolory[0])
print ("Ostatni kolor:",kolory[-1])
kolory.append('pomarańczowy')
kolory.append('różowy')
del kolory[2]
print(kolory)