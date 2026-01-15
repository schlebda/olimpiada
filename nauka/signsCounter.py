print('Podaj słowo lub zdanie: ')
word = input()
print('Podaj literę do policzenia: ')
letter = input()
counter = 0
for l in word:
    if l  == letter:
        counter += 1
print('Litera \'{}\' występuje {} razy.'.format(letter, counter))
