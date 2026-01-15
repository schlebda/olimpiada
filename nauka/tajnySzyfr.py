# Zadanie 2.1: Tajny szyfr
# Napisz program, który poprosi użytkownika o hasło, a następnie zamieni wszystkie litery
# 'a' na '@',
# 'e' na '3',
# 'o' na '0'
# i 'i' na '1', tworząc "tajny szyfr".

print('PODAJ HASŁO:')
haslo = input()
new_haslo = haslo.replace('a','@').replace('e','3').replace('o','-').replace('i','1')
print('OTO TWOJE HASLO:')
print(new_haslo)
