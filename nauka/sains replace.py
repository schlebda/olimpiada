print('Podaj słowo lub zdanie:')
word = input()
vowels = ['a', 'ą','e','ę', 'i', 'o', 'u', 'y'  ]
for v in vowels:
    word = word.replace(v, '*')
print('Tekst po zamianie' ,word)